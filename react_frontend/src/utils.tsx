export class TimeUtilities {

    /** Returns a string of the given date in the format: January 31, 2024 */
    public static getDate(date: Date): string {
        return `${this.getMonthName(date.getMonth())} ${date.getDate()}, ${date.getFullYear()}`
    }

    /** Returns a string of today's date in the format: January 31, 2024 */
    public static getCurrentDate(): string {
        const today = new Date(Date.now())
        return this.getDate(today)
    }

    /** Returns a timestamp string in the format: 2024-01-31 (Wed) \@15:30 */
    public static getTimeStamp(date: Date): string {
        return `${date.getFullYear()}-${date.getMonth() + 1}-${date.getDate()} (${this.getDayName(date.getDay())}) @${date.getHours()}:${date.getMinutes()}`
    }

    /** Returns a timestamp string in the format: Wednesday January 31, 2024 \@15:30 */
    public static getLongTimeStamp(date: Date): string {
        return `${this.getLongDayName(date.getDay())} ${this.getMonthName(date.getMonth())} ${date.getDate()}, ${date.getFullYear()} @${date.getHours()}:${date.getMinutes()}`
    }

    /** [Deprecated]: Now performed by backend server. */
    public static getDaysRemaing(dueDate: Date): number {
        const sampleDate = new Date("2024-09-21 12:00")
        return Math.ceil((dueDate.getTime() - sampleDate.getTime()) / 1000 / 60 / 60 / 24)
    }

    public static convertToLocal(timestamp: string): string {
        const utcDate = new Date(timestamp)
        return utcDate.toLocaleString()
    }

    private static getDayName(dayNumber: number): string {
        let dayName = ""
        switch (dayNumber) {
            case 0:
                dayName = "Sun"
                break
            case 1:
                dayName = "Mon"
                break
            case 2:
                dayName = "Tue"
                break
            case 3:
                dayName = "Wed"
                break
            case 4:
                dayName = "Thu"
                break
            case 5:
                dayName = "Fri"
                break
            case 6:
                dayName = "Sat"
                break
        }
        return dayName
    }

    private static getLongDayName(dayNumber: number): string {
        let dayName = ""
        switch (dayNumber) {
            case 0:
                dayName = "Sunday"
                break
            case 1:
                dayName = "Monday"
                break
            case 2:
                dayName = "Tuesday"
                break
            case 3:
                dayName = "Wednesday"
                break
            case 4:
                dayName = "Thursday"
                break
            case 5:
                dayName = "Friday"
                break
            case 6:
                dayName = "Saturday"
                break
        }
        return dayName
    }

    private static getMonthName(monthNumber: number): string {
        let monthName = ""
        switch (monthNumber) {
            case 0:
                monthName = "January"
                break
            case 1:
                monthName = "February"
                break
            case 2:
                monthName = "March"
                break
            case 3:
                monthName = "April"
                break
            case 4:
                monthName = "May"
                break
            case 5:
                monthName = "June"
                break
            case 6:
                monthName = "July"
                break
            case 7:
                monthName = "August"
                break
            case 8:
                monthName = "September"
                break
            case 9:
                monthName = "October"
                break
            case 10:
                monthName = "November"
                break
            case 11:
                monthName = "December"
                break
        }
        return monthName
    }
}


export class MiscUtilities {

    public static makeStringFromArray(list: string[]): string {
        let string = list[0]

        if (list.length > 1) {
            list.slice(1).forEach(item => {  // start the looping at index 1
                string = `${list}, ${item}`
            })
        }

        return string
    }

    public static makeListItemsFromArray(list: string[]) {
        let listItems

        if (list && list.length > 0) {
            listItems = list.map(address => {
                return (<li key={address}>
                    {address}
                </li>)
            })
        }

        return listItems
    }
}