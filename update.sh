#!/bin/bash
#
# Jeff Cassell -- jeffrey.cassell@utsa.edu
# FEB2025
# Please contact me with any suggestions/corrections!
#

#############
# Variables #
#############

reactDeployDirectory=/var/www/iotinventory
scriptDirectory=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )
database=$scriptDirectory/instance/database.sqlite
backupsLimit=5
warning="    [WARNING]"
error="    [ERROR]"

#############
# Functions #
#############

checkForRoot(){
	if [ $(id -u) = 0 ]; then
		echo "$error Run script without root. Exiting."
		exit 1
	fi
}

# $1=process-to-find
processIsRunning(){ pgrep "$1" > /dev/null; }

updateExists(){
    # agent_run_state: 0=agent running w/ key; 1=agent w/o key; 2=agent not running
    agent_run_state=$(ssh-add -l >| /dev/null 2>&1; echo $?)
    
    echo
    echo "Ensuring SSH key is accessible..."

    if [ ! "$SSH_AUTH_SOCK" ] || [ $agent_run_state = 2 ]; then
        eval "$(ssh-agent -s)"
        ssh-add
    elif [ "$SSH_AUTH_SOCK" ] && [ $agent_run_state = 1 ]; then
        ssh-add
    fi

    echo
    echo "Checking repository for updates..."
    (cd "$scriptDirectory"
    git fetch || exit 1
    git status | grep -q "branch is up to date")
    
    # if the last command executed successfully, no update is needed
    if [ $? = 0 ]; then
        echo "No updates found."
        return 1
    else
	    return 0
    fi
}

pullUpdate(){
    (cd "$scriptDirectory"
    git pull)
    [ $? = 0 ] || exit 1
}

updateFrontend(){

    buildReactApp(){
        echo
        echo "Installing React dependencies..."

        # The parenthesis denote executing a "list" (commands) from
        # within a subshell
        (cd $scriptDirectory/react_frontend
        sudo npm install > /dev/null || exit 1
	    sudo npm audit fix > /dev/null

        echo
        echo "Building React app..."
        sudo npm run build > /dev/null) || exit 1
    }

    copyReactBuildToDeployDirectory(){
        echo
        echo "Deploying build to deploy directory..."
        sudo cp -r "$scriptDirectory/react_frontend/dist/"* $reactDeployDirectory || exit 1
    }

    buildReactApp
    copyReactBuildToDeployDirectory
}

updateBackend(){

    activateVirtualEnvironment(){
        echo
        echo "Activating Python virtual environment..."
        source $scriptDirectory/python_backend/venv/bin/activate

        # FLASK_APP environment variable is needed by <flask> commands
        # in case FLASK_APP was already being used, we store the current value
        export OLD_FLASK_APP=$FLASK_APP
	    export FLASK_APP=$scriptDirectory/runPythonBackend.py
    }

    deactivateVirtualEnvironment(){
        echo
        echo "Deactivating Python virtual environment..."
        deactivate
        
        # doesn't need an export, because the variable is already in the environment (from activation)
        FLASK_APP=$OLD_FLASK_APP
        unset OLD_FLASK_APP

        # if FLASK_APP wasn't set to begin with, we just remove it too
        [ -z "$FLASK_APP" ] && unset FLASK_APP
    }

    installDependencies(){
        echo
        echo "Installing python dependencies..."
        pip install -r "$scriptDirectory/python_backend/requirements.txt" > /dev/null
    }

    databaseExists(){ [ -f $database ]; }

    performMigration(){

	    flaskCommand(){
            # sudo won't know where flask is (due to PATH changing) so we have to use <which> here
            # $@: specifies all passed arguments
            # The quotes are important, otherwise anything with spaces will be treated as
            # individual arguments.
            sudo --preserve-env=FLASK_APP $(which flask) "$@"
        }

        backupsFull(){
            # number of current backups
            backupsNumber=$(ls -1 "$database.back"* | wc -l)

            # is number of backups > the backups limit
            [ $backupsNumber -gt $backupsLimit ]
        }

        backupDatabase(){
            echo
            echo "Backing up database..."

            # database.sqlite.back__2025-12-09__12:45:13
            sudo cp "$database" "$database".back__$(date +%F__%H:%M:%S)
        }

        cleanupBackups(){
            echo "Database backups exceed the limit of $backupsLimit."

            while backupsFull; do
                # remove the oldest backup
                file=$(ls -1q "$database.back"* | head -1)

                # confirm every remove
                sudo rm -i "$file"

                # if they choose not to delete, break out of loop
                [ ! -f "$file" ] || break
            done
        }

        migrationIsNeeded(){
            flaskCommand db check &> /dev/null
            
	        # confirm if the check had an exit status other than zero (update needed)
            if [ $? != 0 ]; then
                echo "Database changes detected, migration is needed."
                return 0
            fi

            return 1
        }

        migrationDirectoryExists(){ [ -d "$scriptDirectory/migrations" ]; }

        initMigrations(){
            echo
            echo "Creating migrations directory..."
            flaskCommand db init
        }

        migrationIsNeeded || return
        backupDatabase || exit 1
        cleanupBackups || exit 1
        
        echo
        echo "Performing migration..."

        migrationDirectoryExists || initMigrations || exit 1

        flaskCommand db migrate -m "autogenerated migration" > /dev/null || return
        flaskCommand db upgrade > /dev/null || return
    }

    activateVirtualEnvironment

    if ! installDependencies; then
        deactivateVirtualEnvironment
        exit 1
    fi

    if ! databaseExists; then
        deactivateVirtualEnvironment
        return
    fi

    if ! performMigration; then
        deactivateVirtualEnvironment
        return
    fi

    deactivateVirtualEnvironment
}

restartServerProcesses(){

    restartNginx(){
        if ! processIsRunning "nginx"; then
            echo
            echo "Starting nginx..."
            sudo systemctl start nginx
        else
            echo
            echo "Restarting nginx..."
            sudo systemctl restart nginx
        fi
    }

    restartSupervisor(){
        if ! processIsRunning "supervisor"; then
            echo
            echo "Starting Supervisor..."
            sudo supervisorctl start all
        else
            echo
            echo "Restarting Supervisor..."
            sudo supervisorctl restart all
        fi
    }

    restartNginx
    restartSupervisor
}

################
# Main program #
################

checkForRoot
updateExists && pullUpdate
updateFrontend
updateBackend
restartServerProcesses
echo "Finished"
