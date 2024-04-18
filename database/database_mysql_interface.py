class MySqlDatabaseInterface:
    """
    The interface that the MySqlDatabase uses to interact with DatabaseItem objects and fill in SQL
    statements. Contains the relevant SQL properties of each object (primary key, table name, etc.).
    Each class that utilizes this interface must also implement an updateProperties() method to manually
    update the SQL properties before making certain function calls.

    Ideally, this would be performed behind the scenes when certain actions are taken (such as updating
    instance values), but this would require that instance values are updated via methods instead of being
    updated directly, and that's much more work than just being careful and keeping meticulous unit tests.
    I'm not writing all those methods if I can help it.
    """
    
    # MySQL interface is currently hardcoded. future database implementations will need to create
    # an abstract base class and move this current MySQL implementation into a subclass, then create the
    # new interface as another subclass

    table: str
    mainKeyName: str  # "user_abc"
    mainKey: str|int  # "abc123"
    columnsString: str  # "userId, firstName, lastName, ..." -- used in database.create()
    columnsStringWithoutId: str  # "firstname, lastName, ..." -- used in database.createWithoutId()
    valuesList: list  # ("abc123", "web", "user", ...) -- used in database.create()
    valuesListWithoutId: list  # ("web", "user", ...) -- used in database.createWithoutId()
    valuesString: str  # "%s, %s, %s, ..." -- used in database.create()
    valuesStringWithoutId: str  # 1 shorter than above -- used in database.createWithoutId()
    updateString: str  # "firstName=%s, lastName=%s, ..."" -- used in database.update()

    def __init__(self,
            table: str,
            MainKeyName: str,
            mainKeyValue: str|int,
            columnsList: list,
            valuesList: list
        ):
        """
        table: str           # "user"
        mainKeyName: str     # "user_abc"
        mainKey: str|int     # "abc123"
        columnsList: list    # ("user_abc", "user_firstName", "user_lastName", ...)
        valuesList: list     # ("abc123", "web", "user", 1, ...)
        """

        def buildValuesVariables():
            valuesString = "%s"
            valuesStringWithoutId = "%s"

            iteration = 0
            for x in range(len(valuesList) - 1):  # skip the one we added above
                if iteration == 0:
                    valuesString += ", %s"
                    iteration = 1
                else:
                    valuesString += ", %s"
                    valuesStringWithoutId += ", %s"
            self.valuesString = valuesString
            self.valuesStringWithoutId = valuesStringWithoutId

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
            columnsStringWithoutId = columnsList[1]  # skip the ID (element 0)
            updateString = f"{columnsList[1]}=%s"  # skip the ID

            iteration = 0
            for column in columnsList:
                if iteration == 0:  # skip the first element for everyone (the ID)
                    iteration += 1
                else:
                    if iteration > 1:  # skip the 2nd element (value we inserted above)
                        updateString += f", {column}=%s"
                        columnsStringWithoutId += f", {column}"

                    columnsString += f", {column}"
                    iteration += 1
            
            self.columnsString = columnsString
            self.columnsStringWithoutId = columnsStringWithoutId
            self.updateString = updateString

        self.table = table
        self.mainKeyName = MainKeyName
        self.mainKey = mainKeyValue
        self.valuesList = valuesList

        if len(columnsList) > 0:
            buildColumnsVariablesAndUpdateString()
        if len(valuesList) > 0:
            buildValuesVariables()
