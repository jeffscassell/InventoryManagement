class MySqlProperties:
    table: str
    primaryKey: str|int  # "abc123" or 0144
    primaryKeyName: str  # "userId"
    columnsString: str  # "userId, firstName, lastName, ..."
    columnsStringWithoutId: str  # "firstname, lastName, ..."   --------- do we use this?
    valuesList: list  # ("abc123", "web", "user", ...)
    valuesListWithoutId: list  # ("web", "user", ...)
    valuesString: str  # "%s, %s, %s, ..."
    updateString: str  # "firstName=%s, lastName=%s, ...""

    def __init__(self,
                 table: str,
                 primaryKey: str|int,
                 primaryKeyName: str,
                 columnsList: list,
                 valuesList: list
        ):
        """
        table: str           # "users"
        primaryKey: str|int  # "abc123" or 0144
        primaryKeyName: str  # "userId"
        columnsList: list   # ("userId", "firstName", "lastName", ...)
        valuesList: list    # ("abc123", "web", "user", 1, ...)
        """

        def buildValuesVariables():
            valuesPlaceholders = "%s"
            if len(valuesList) > 1:
                for x in range(len(valuesList) - 1):  # skip the one we added above
                    valuesPlaceholders += ", %s"
            self.valuesString = valuesPlaceholders

            iteration = 0
            valuesListWithoutId = []
            for value in valuesList:
                if iteration == 0:
                    iteration += 1
                else:
                    valuesListWithoutId.append(value)
            self.valuesListWithoutId = valuesListWithoutId
        
        def buildColumnsVariablesAndUpdateString():
            columnsString = columnsList[0]
            # columnsStringWithoutId = ""
            updateString = f"{columnsList[1]}=%s"  # skip the id (element 0)

            iteration = 0
            for column in columnsList:
                if iteration == 0:
                    iteration += 1
                else:
                    if iteration > 1:
                        updateString += f", {column}=%s"  # skip the value we inserted above

                    columnsString += f", {column}"
                    # columnsStringWithoutId += f", {column}"
                    iteration += 1
            
            self.columnsString = columnsString
            #self.columnsStringWithoutId = columnsWithoutId
            self.updateString = updateString

        self.table = table
        self.primaryKey = primaryKey
        self.primaryKeyName = primaryKeyName
        self.valuesList = valuesList
        if len(columnsList) > 0:
            buildColumnsVariablesAndUpdateString()
        if len(valuesList) > 0:
            buildValuesVariables()
