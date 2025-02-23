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
        source "$scriptDirectory/python_backend/venv/bin/activate"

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
        sudo -E -H $(which pip) install -r "$scriptDirectory/python_backend/requirements.txt" > /dev/null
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

        backupsWithinLimit(){
            # number of current backups
            backupsNumber=$(ls -1 "$database.back"* | wc -l)

            # is number of backups > the backups limit
            if [ $backupsNumber -gt $backupsLimit ]; then
		        echo
            	echo "$warning Database backups full."
                echo "$warning $backupsNumber backups exceed the limit of $backupsLimit"
                return 1
    	    else
               return 0
            fi
        }

        cleanupBackups(){
            while ! backupsWithinLimit; do
                # remove the oldest backup
                file=$(ls -1q "$database.back"* | head -1)

                # confirm every remove
                sudo rm -i "$file" || return

                # if they choose not to delete, break out of loop
                [ ! -f "$file" ] || break
            done
        }

        backupDatabase(){
            echo
            echo "Backing up database..."

            # database.sqlite.back__2025-12-09__12:45:13
            sudo cp "$database" "$database".back__"$(date +%F__%H:%M:%S)" || return
	    
	        cleanupBackups || return
        }

        getDatabaseStatus(){
            status=$(flaskCommand db check 2>&1)
            
	        # confirm if the check had an exit status other than zero (update needed)
            if [ $? != 0 ]; then
                # Database needs migration script to be made
                echo "$status" | grep -q "upgrade operations detected"
                [ $? = 0 ] && return 1
                
                # Migration script was already made but hasn't been run yet
                echo "$status" | grep -q "database is not up to date"
                [ $? = 0 ] && return 2
                
                # Any other thing isn't prepared for and needs special handling,
                # so send the output to the user to deal with
                echo "$status"
                return 3
            fi
        }

        migrationDirectoryExists(){ [ -d "$scriptDirectory/migrations" ]; }

        initMigrations(){
            echo
            echo "Creating migrations directory..."
            flaskCommand db init > /dev/null
        }

	    generateMigrationScript(){
            # do not generate another script if there are any that haven't been run
            # (probably from a prior error when attempting to upgrade)
            flaskCommand db migrate -m "autogenerated migration" &> /dev/null

            if [ $? = 0 ]; then
                echo
                echo "Migration script generated."
            else
                echo
                echo "$error Problem generating migration script."
                return 1
            fi
        }

        runMigrationScript(){
            flaskCommand db upgrade &> /dev/null
            if [ $? = 0 ]; then
                echo
                echo "Migration script run."
            else
                echo
                echo "$error Problem running migration script."
                return 1
            fi
        }

        # 0=up-to-date, 1=migration script needs to be made, 2=migration script needs to run
        dbstatus=$(getDatabaseStatus; echo $?)

        if [ ! "$dbstatus" = 0 ]; then
            echo
            echo "$warning Database changes detected, migration is needed."
            echo
            echo "Performing migration..."

            migrationDirectoryExists || initMigrations || return

            if backupDatabase; then
                if [ "$dbstatus" = 1 ]; then
                    generateMigrationScript || return
                    runMigrationScript || return
                elif [ "$dbstatus" = 2 ]; then
                    runMigrationScript || return
                else
                    echo "$error Unknown error"
                    return 1
                fi
            else
                echo
                echo "$error Problem backing up database."
                return 1
            fi
        fi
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
        exit 1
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
