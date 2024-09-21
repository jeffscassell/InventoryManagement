import React from 'react'
import PaginatedRecords from '../components/PaginatedRecords'



interface Record {
    dateCheckedOut: Date,
    dateDue: Date,
    dateCheckedIn: Date | null,
    inventorySerial: string,
    name: string
}

export default function History() {

    // for dev testing
    const sampleCurrentDate = new Date("2024-09-21 12:00")
    const sampleRecords: Record[] = [
        // almost due (within 1 day?) -- should show a warning
        {
            dateCheckedOut: new Date("2024-08-22 10:30"),
            dateDue: new Date("2024-09-22 10:30"),
            dateCheckedIn: null,
            inventorySerial: "ICF-00001",
            name: "Linux Basics for Hackers (almost overdue)"
        },
        // overdue -- should show an alert
        {
            dateCheckedOut: new Date("2024-08-22 10:30"),
            dateDue: new Date("2024-09-20 10:30"),
            dateCheckedIn: null,
            inventorySerial: "ICF-00002",
            name: "Raspberry Pi 2 Kit (overdue)"
        },
        // checked in already -- display normally
        {
            dateCheckedOut: new Date("2024-08-22 10:31"),
            dateDue: new Date("2024-09-22 10:31"),
            dateCheckedIn: new Date("2024-09-19 11:20"),
            inventorySerial: "ICF-00003",
            name: "USB Wi-Fi Network Adapter"
        }
    ]



    // fetch history from API
    React.useEffect(() => {
        //
    }, [])



    // display in a table
    return (
        <PaginatedRecords data={sampleRecords} rowsPerPage={2} />
    )
}
