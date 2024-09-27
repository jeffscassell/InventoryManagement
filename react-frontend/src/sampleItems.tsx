interface Book {
    inventorySerial: string,
    bookId: number,
    title: string,
    author: string | string[],
    isbn: string,
    edition: string | null,
    year: number | null,
    pageCount: number | null
}

export const books: Book[] = [
    {
        inventorySerial: "ICF-00001",
        bookId: 0,
        title: "Linux Basics for Hackers",
        author: "OccupyTheWeb",
        isbn: "9781593278557",
        year: 2019,
        pageCount: 211,
        edition: "1st"
    }, {
        inventorySerial: "ICF-00004",
        bookId: 1,
        title: "Hacking APIs",
        author: "Corey Ball",
        isbn: "9781718502444",
        year: 2022,
        pageCount: 333,
        edition: "1st"
    }, {
        inventorySerial: "ICF-00005",
        bookId: 2,
        title: "C Programming Language",
        author: ["Brian Kernighan", "Dennis Ritchie"],
        isbn: "9780131103627",
        year: 1988,
        pageCount: 279,
        edition: "2nd"
    }
]

interface Equipment {
    inventorySerial: string,
    equipmentId: number
    name: string,
    manufacturer: string,
    type: string | null,
    description: string | null
}

export const equipment: Equipment[] = [
    {
        inventorySerial: "ICF-00002",
        equipmentId: 0,
        name: "Raspberry Pi 2 Kit",
        manufacturer: "Sony UK Technology Centre",
        type: "Computer",
        description: "A small single-board computer running on ARM 64-bit architecture."
    }, {
        inventorySerial: "ICF-00003",
        equipmentId: 1,
        name: "USB Wi-Fi Network Adapter",
        manufacturer: "TP-Link",
        type: "Network Card",
        description: "A USB 3.0 network adapter for Wi-Fi 6E (802.11ax)."
    }, {
        inventorySerial: "ICF-00007",
        equipmentId: 2,
        name: "Work Laptop",
        manufacturer: "Dell",
        type: "Computer",
        description: "A laptop running Ubuntu 22.14 LTS."
    }
]

interface Device {
    inventorySerial: string,
    deviceId: number,

}

export const devices: Device[] = [
    {
        inventorySerial: "ICF-00006",
        
    }
]