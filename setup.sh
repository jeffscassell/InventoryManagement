#!/bin/bash

#############
# Variables #
#############

adminEmail=
supervisorLogsLocation=/var/log/iotinventory
supervisorConfig=/etc/supervisor/conf.d/iotinventory.conf
nginxConfig=/etc/nginx/sites-available/iotinventory
reactDeployDirectory=/var/www/iotinventory
dependencies="python3 python3-venv supervisor nginx sqlite3 nodejs npm"
scriptDirectory=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )
envFile=$scriptDirectory/python_backend/.env
warning="    [WARNING]"
error="    [ERROR]"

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

installDependencies(){
    apt install -y $dependencies
}

checkDependencies(){
    pythonMeetsRequirements(){
        version=($(python3 --version))  # Python 3.12.0
        version=($(echo ${version[1]} | tr "." " "))  # 3 12 0
        major=${version[0]}  # 3
        minor=${version[1]}  # 12

        [ $major -ge 3 ] || return
        [ $minor -ge 11 ] || return
    }

    reactMeetsRequirements(){
        version=($(nodejs -v | tr "." " "))  # v18.9.1
        version=${version[0]:1}  # 18

        [ $version -ge 18 ] || return
    }

    isInstalled(){ dpkg -s "$1" 2> /dev/null | grep -q "install ok installed"; }
	printMissingDependency(){ echo "$error <$1> package missing."; }

	missingDependency=0

	for dependency in $dependencies; do
		if ! isInstalled "$dependency"; then
			missingDependency=1
			printMissingDependency "$dependency"
		fi
	done

	if [ $missingDependency = 1 ]; then
		installDependencies || exit 1
    else
        echo "Dependencies OK"
	fi

    if ! pythonMeetsRequirements; then
        echo "$error Python must be at least version 3.11"
        exit 1
    fi

    if ! reactMeetsRequirements; then
        echo "$error React must be at least version 18"
        exit 1
    fi

}

checkNginxSetup(){
    validateNginxConfig(){
        isValid=0
        [ -e "$nginxConfig" ] || isValid=1
        grep -q "proxy_pass http://localhost:8000;" "$nginxConfig" &> /dev/null || isValid=1

        if [ $isValid = 1 ]; then
            echo "$warning missing or invalid Nginx config file"
            echo -n "Creating config file... "
            createNginxConfig || exit 1
        else
            echo "Nginx config OK"
        fi
    }

    createNginxConfig(){
        echo "" > $nginxConfig
        echo "server {" >> $nginxConfig
        echo "   listen 80;" >> $nginxConfig
        echo "" >> $nginxConfig
        echo "   # tells nginx what traffic to handle using this configuration, using the" >> $nginxConfig
        echo "   # Host field in the request headers" >> $nginxConfig
        echo "   server_name iotinventory.com;" >> $nginxConfig
        echo "" >> $nginxConfig
        echo "   # react frontend" >> $nginxConfig
        echo "   location / {" >> $nginxConfig
        echo "      root /var/www/iotinventory;" >> $nginxConfig
        echo '      try_files $uri $uri/ /index.html;' >> $nginxConfig
        echo "   }" >> $nginxConfig
        echo "" >> $nginxConfig
        echo "   # python backend" >> $nginxConfig
        echo "   location /api {" >> $nginxConfig
        echo "      proxy_pass http://localhost:8000;" >> $nginxConfig
        echo "" >> $nginxConfig
        echo "      # pass the original requested host name by the client to python" >> $nginxConfig
        echo '      proxy_set_header Host $host;' >> $nginxConfig
        echo "" >> $nginxConfig
        echo "      # pass the original IP address of the client to python" >> $nginxConfig
        echo '      proxy_set_header X-Real-IP $remote_addr;' >> $nginxConfig
        echo "   }" >> $nginxConfig
        echo "}" >> $nginxConfig
        unlink /etc/nginx/sites-enabled/default
        ln -s "$nginxConfig" /etc/nginx/sites-enabled/
    }

    validateNginxConfig
}

makeFirstAdminUser(){
    if [ -z "$adminEmail" ]; then
        echo "$warning The admin email variable in this script is empty, cannot create an admin yet"
        echo "Edit this script's adminEmail variable and run again"
    else
        echo "Creating admin user"
        sqlite3 $scriptDirectory/instance/database.sqlite "UPDATE user SET is_admin=1 WHERE email="$adminEmail";" && echo "Admin created" || echo "Error creating admin"
    fi
}

checkPythonSetup(){
    createVirtualEnvironment(){
        echo "Creating Python virtual environment"
        python3 -m venv $scriptDirectory/python_backend/venv
    }

    installPythonDependencies(){
        echo "Installing Python dependencies"
        source $scriptDirectory/python_backend/venv/bin/activate
        pip install -r "$scriptDirectory/python_backend/requirements.txt"
        pip install gunicorn
        deactivate
    }

    createEnvironmentVariables(){
        echo "Creating backend's .env file"
        echo "ACCESS_TOKEN_SECRET=\"$(python3 -c "import secrets; print(secrets.token_hex(64))")\"" > $envFile
        echo "REFRESH_TOKEN_SECRET=\"$(python3 -c "import secrets; print(secrets.token_hex(64))")\"" >> $envFile
    }
    
    if [ ! -e "$scriptDirectory/python_backend/venv" ]; then
        createVirtualEnvironment
        installPythonDependencies
        createEnvironmentVariables
    else
        echo "Python setup OK"
    fi
}

checkReactSetup(){
    buildReactApp(){
        echo "Installing React dependencies"
        (cd $scriptDirectory/react_frontend
        npm install || exit 1
        echo "Building React app"
        npm run build || exit 1)
    }

    copyBuildToDeployDirectory(){
        echo "Creating deploy directory"
        mkdir /var/www/iotinventory
        echo "Deploying build to deploy directory"
        cp -r "$scriptDirectory/react_frontend/dist/"* $reactDeployDirectory || exit 1
    }

    changeOwnerOfDeployDirectory(){
        chown -R root:www-data $reactDeployDirectory
    }

    runNginxProcess(){
        if ! processIsRunning "nginx"; then
            echo "Starting nginx"
            systemctl start nginx
        else
            echo "Reloading nginx"
            systemctl reload nginx
        fi
    }

    if [ ! -e "$reactDeployDirectory" ]; then
        buildReactApp
        copyBuildToDeployDirectory
        changeOwnerOfDeployDirectory
        runNginxProcess
    else
        runNginxProcess
        echo "React setup OK"
    fi
}

checkSupervisorSetup(){
    validateSupervisorConfig(){
        if [ ! -e "$supervisorConfig" ]; then
            createSupervisorConfig
        else
            echo "Supervisor config OK"
        fi
    }

    createSupervisorConfig(){
        echo "Creating supervisor config"
        echo "" > $supervisorConfig
        echo "[program:iotinventory]" >> $supervisorConfig
        echo "directory=$scriptDirectory" >> $supervisorConfig
        echo "command=$scriptDirectory/python_backend/venv/bin/gunicorn -w 3 -e FLASK_ENV=production -e FLASK_DEBUG=0 runPythonBackend:app" >> $supervisorConfig
        echo "autostart=true" >> $supervisorConfig
        echo "autorestart=true" >> $supervisorConfig
        echo "stopasgroup=true" >> $supervisorConfig
        echo "killasgroup=true" >> $supervisorConfig
        echo "stderr_logfile=/var/log/iotinventory/error.log" >> $supervisorConfig
        echo "stdout_logfile=/var/log/iotinventory/output.log" >> $supervisorConfig
    }

    validateSupervisorLogs(){
        if [ ! -e "$supervisorLogsLocation/output.log" ]; then
            createSupervisorLogs
        else
            echo "Supervisor logs OK"
        fi
    }

    createSupervisorLogs(){
        echo "Creating supervisor logs"
        mkdir $supervisorLogsLocation
        touch $supervisorLogsLocation/error.log
        touch $supervisorLogsLocation/output.log
    }

    runSupervisorProcess(){
        if ! processIsRunning "supervisor"; then
            echo "Starting supervisor"
            supervisorctl start all
        else
            echo "Reloading supervisor"
            supervisorctl reload
        fi
    }

    validateSupervisorConfig || return
    validateSupervisorLogs || return
    runSupervisorProcess
}

################
# Main program #
################

checkForRoot
checkDependencies
checkNginxSetup
checkPythonSetup
checkReactSetup
checkSupervisorSetup
makeFirstAdminUser
echo "Finished"