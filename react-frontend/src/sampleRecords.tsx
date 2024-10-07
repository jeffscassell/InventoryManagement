import { Record } from "./types"



export const sampleAllRecords: Record[] = [
    // almost due -- should show a warning (within 1 day?)
    {
        recordId: 1,
        name: "Linux Basics for Hackers",
        inventorySerial: "ICF-1000",
        inventoryType: "Book",
        dateCheckedOut: new Date("2024-08-22 10:30"),
        dateDue: new Date("2024-09-22 10:30"),
        dateCheckedIn: null,
    },
    // overdue -- should show an alert
    {
        recordId: 2,
        name: "Raspberry Pi 2 Kit",
        inventorySerial: "ICF-1001",
        inventoryType: "Equipment",
        dateCheckedOut: new Date("2024-08-22 10:30"),
        dateDue: new Date("2024-09-20 10:30"),
        dateCheckedIn: null
    },
    // checked in already -- display normally
    {
        recordId: 3,
        name: "USB Wi-Fi Network Adapter",
        inventorySerial: "ICF-1002",
        inventoryType: "Equipment",
        dateCheckedOut: new Date("2024-08-22 10:31"),
        dateDue: new Date("2024-09-22 10:31"),
        dateCheckedIn: new Date("2024-09-19 11:20")
    }
]

export const sampleCurrentRecords: Record[] = [
    // almost due (within 1 day?) -- should show a warning
    {
        recordId: 1,
        name: "Linux Basics for Hackers",
        inventorySerial: "ICF-1012",
        inventoryType: "Book",
        dateCheckedOut: new Date("2024-08-22 10:30"),
        dateDue: new Date("2024-09-22 10:30"),
        dateCheckedIn: null,
    },
    // overdue -- should show an alert
    {
        recordId: 2,
        name: "Raspberry Pi 2 Kit",
        inventorySerial: "ICF-1001",
        inventoryType: "Equipment",
        dateCheckedOut: new Date("2024-08-22 10:30"),
        dateDue: new Date("2024-09-20 10:30"),
        dateCheckedIn: null
    }
]
