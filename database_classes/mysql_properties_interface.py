class MySqlProperties:
    """
    The interface that the MySqlDatabase uses to interact with DatabaseItem objects and fill in SQL
    statements. Contains the relevant SQL properties of each object (primary key, table name, etc.).
    Each class that utilizes this interface must also implement an updateProperties() method to manually
    update the SQL properties before making certain function calls.

    Ideally, this would be performed behind the scenes when certain actions are taken (such as updating
    instance values), but this would require that instance values are updated via methods instead of being
    updated directly, and that's much more work than just being careful and keeping meticulous unit tests.
    
    For the sake of saving time, this class is directly coupled to the MySqlDatabase class, but it should
    technically be abstracted out to be independent of SQL (this class should inherit from an abstract base
    class called something like DatabaseProperties).
    """

    table: str
    primaryKeyName: str  # "userId"
    primaryKey: str|int  # "abc123" or 0144
    columnsString: str  # "userId, firstName, lastName, ..."
    columnsStringWithoutId: str  # "firstname, lastName, ..."   --------- do we use this?
    valuesList: list  # ("abc123", "web", "user", ...)
    valuesListWithoutId: list  # ("web", "user", ...)
    valuesString: str  # "%s, %s, %s, ..."
    updateString: str  # "firstName=%s, lastName=%s, ...""

    def __init__(self,
                 table: str,
                 primaryKeyName: str,
                 primaryKey: str|int,
                 columnsList: list,
                 valuesList: list
        ):
        """
        table: str           # "users"
        primaryKeyName: str  # "userId"
        primaryKey: str|int  # "abc123" or 0144
        columnsList: list    # ("userId", "firstName", "lastName", ...)
        valuesList: list     # ("abc123", "web", "user", 1, ...)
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
        self.primaryKeyName = primaryKeyName
        self.primaryKey = primaryKey
        self.valuesList = valuesList
        if len(columnsList) > 0:
            buildColumnsVariablesAndUpdateString()
        if len(valuesList) > 0:
            buildValuesVariables()
