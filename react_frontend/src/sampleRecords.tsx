import { Record } from "./types"



export const sampleAllRecords: Record[] = [
    // almost due -- should show a warning (within 1 day?)
    {
        id: "1",
        userId: "1",
        name: "Linux Basics for Hackers",
        inventorySerial: "ICF-1000",
        itemType: "Book",
        dateCheckedOut: new Date("2024-08-22 10:30").toISOString(),
        dateDue: new Date("2024-09-22 10:30").toISOString(),
        dateCheckedIn: null,
        daysRemaining: 1
    },
    // overdue -- should show an alert
    {
        id: "2",
        userId: "1",
        name: "Raspberry Pi 2 Kit",
        inventorySerial: "ICF-1001",
        itemType: "Equipment",
        dateCheckedOut: new Date("2024-08-22 10:30").toISOString(),
        dateDue: new Date("2024-09-20 10:30").toISOString(),
        dateCheckedIn: null,
        daysRemaining: -2
    },
    // checked in already -- display normally
    {
        id: "3",
        userId: "1",
        name: "USB Wi-Fi Network Adapter",
        inventorySerial: "ICF-1002",
        itemType: "Equipment",
        dateCheckedOut: new Date("2024-08-22 10:31").toISOString(),
        dateDue: new Date("2024-09-22 10:31").toISOString(),
        dateCheckedIn: new Date("2024-09-19 11:20").toISOString(),
        daysRemaining: null
    }
]

export const sampleOpenRecords: Record[] = [
    // almost due (within 1 day?) -- should show a warning
    {
        id: "1",
        userId: "1",
        name: "Linux Basics for Hackers",
        inventorySerial: "ICF-1012",
        itemType: "Book",
        dateCheckedOut: new Date("2024-08-22 10:30").toISOString(),
        dateDue: new Date("2024-09-22 10:30").toISOString(),
        dateCheckedIn: null,
        daysRemaining: 1
    },
    // overdue -- should show an alert
    {
        id: "2",
        userId: "1",
        name: "Raspberry Pi 2 Kit",
        inventorySerial: "ICF-1001",
        itemType: "Equipment",
        dateCheckedOut: new Date("2024-08-22 10:30").toISOString(),
        dateDue: new Date("2024-09-20 10:30").toISOString(),
        dateCheckedIn: null,
        daysRemaining: -2
    }
]
