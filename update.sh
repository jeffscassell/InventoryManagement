#!/bin/bash

#############
# Variables #
#############

reactDeployDirectory=/var/www/iotinventory
scriptDirectory=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )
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

    installDependencies(){
        echo ""
        echo "Installing python dependencies..."
        echo ""
        pip install -r "$scriptDirectory/python_backend/requirements.txt"
    }

    activateVirtualEnvironment
    installDependencies
}

#!/bin/bash

# Check if migrations directory exists
if [ ! -d "migrations" ]; then
    echo "Initializing migrations directory..."
    flask db init
    if [ $? -ne 0 ]; then
        echo "Failed to initialize migrations"
        exit 1
    fi
fi

# Generate migration
echo "Generating migration..."
flask db migrate -m "$1"
if [ $? -ne 0 ]; then
    echo "Failed to generate migration"
    exit 1
fi

# Prompt user to review
read -p "Please review the migration script in migrations/versions/. Continue with upgrade? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Applying migration..."
    flask db upgrade
    if [ $? -eq 0 ]; then
        echo "Migration successful!"
    else
        echo "Migration failed"
        exit 1
    fi
else
    echo "Migration cancelled"
    exit 1
fi

################
# Main program #
################

checkForRoot
pullUpdates
updateFrontend
echo "Finished"