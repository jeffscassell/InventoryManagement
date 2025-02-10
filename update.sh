#!/bin/bash

#############
# Variables #
#############

reactDeployDirectory=/var/www/iotinventory
scriptDirectory=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )
database=$scriptDirectory/instance/database.sqlite
backupsLimit=5
warning="    [WARNING]"
error="    [ERROR]"

export FLASK_APP="$scriptDirectory/runPythonBackend.py"

#############
# Functions #
#############

checkForRoot(){
	if [ ! $(id -u) = 0 ]; then
		echo "$error Script must be run with super user privileges (root). Exiting."
		exit 1
	fi
}

# $1=process-to-find
processIsRunning(){ pgrep $1 > /dev/null; }

pullUpdates(){
    echo ""
    echo "Pulling updates from repository..."
    echo ""
    git pull | exit 1
}

updateFrontend(){

    buildReactApp(){
        echo ""
        echo "Installing React dependencies..."
        echo ""
        (cd $scriptDirectory/react_frontend
        npm install || exit 1
        echo "Building React app"
        npm run build || exit 1)
    }

    copyReactBuildToDeployDirectory(){
        echo ""
        echo "Deploying build to deploy directory..."
        echo ""
        cp -r "$scriptDirectory/react_frontend/dist/"* $reactDeployDirectory || exit 1
    }

    buildReactApp
    copyReactBuildToDeployDirectory
}

updateBackend(){

    activateVirtualEnvironment(){
        source $scriptDirectory/python_backend/venv/bin/activate
    }

    deactivateVirtualEnvironment(){
        deactivate
    }

    installDependencies(){
        echo ""
        echo "Installing python dependencies..."
        echo ""
        pip install -r "$scriptDirectory/python_backend/requirements.txt"
    }

    databaseExists(){
        [ -f $database ]
    }

    migrationIsNeeded(){
        flask db check &> /dev/null
        
        # confirm if the check had an exit status other than zero
        [ $? != 0 ]
    }

    backupsFull(){
        # number of current backups
        backupsNumber=$(ls -1 "$database.back"* | wc -l)

        # is number of backups >= the backups limit
        [ $backupsNumber -ge $backupsLimit ]
    }

    backupDatabase(){
        echo ""
        echo "Backing up database..."
        echo ""

        # database.sqlite.back__2025-12-09__12:45:13
        cp $database $database.back__$(date +%F__%H:%M:%S)
    }

    cleanupBackups(){
        while backupsFull
        do
            # remove the oldest backup
            file=$(ls -1q "$database.back"* | head -1)

            # confirm every remove
            rm -i "$file"
        done
    }

    performMigration(){
        flask db upgrade
    }

    activateVirtualEnvironment
    installDependencies
    [ databaseExists ] || return
    [ migrationIsNeeded ] || return
    backupDatabase || exit 1
    cleanupBackups
    performMigration || exit 1
    deactivateVirtualEnvironment
}

reloadServerProcesses(){

    reloadNginx(){
        if ! processIsRunning "nginx"; then
            echo ""
            echo "Starting nginx..."
            echo ""
            systemctl start nginx
        else
            echo ""
            echo "Reloading nginx..."
            echo ""
            systemctl reload nginx
        fi
    }

    reloadSupervisor(){
        if ! processIsRunning "supervisor"; then
            echo ""
            echo "Starting Supervisor..."
            echo ""
            supervisorctl start all
        else
            echo ""
            echo "Reloading Supervisor..."
            echo ""
            supervisorctl reload
        fi
    }

    reloadNginx
    reloadSupervisor
}

################
# Main program #
################

checkForRoot
pullUpdates
updateFrontend
updateBackend
reloadServerProcesses
echo "Finished"