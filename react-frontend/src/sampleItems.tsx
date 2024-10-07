export interface BookGroup {
    bookId: number,
    title: string,
    author: string | string[],
    isbn: string,
    edition: string | null,
    year: number | null,
    pageCount: number | null,
    numAvailable: number,
    numTotal: number
}

export const bookGroups: BookGroup[] = [
    {
        bookId: 0,
        title: "Linux Basics for Hackers",
        author: "OccupyTheWeb",
        isbn: "9781593278557",
        year: 2019,
        pageCount: 211,
        edition: "1st",
        numAvailable: 1,
        numTotal: 3
    }, {
        bookId: 1,
        title: "Hacking APIs",
        author: "Corey Ball",
        isbn: "9781718502444",
        year: 2022,
        pageCount: 333,
        edition: "1st",
        numAvailable: 0,
        numTotal: 1
    }, {
        bookId: 2,
        title: "C Programming Language",
        author: ["Brian Kernighan", "Dennis Ritchie"],
        isbn: "9780131103627",
        year: 1988,
        pageCount: 279,
        edition: "2nd",
        numAvailable: 1,
        numTotal: 1
    }
]

export interface Book {
    itemId: number,
    bookId: number,
    inventorySerial: string,
    title: string,
    author: string | string[],
    isbn: string,
    edition: string | null,
    year: number | null,
    pageCount: number | null,
    isAvailable: boolean,
    currentHolder: string | null
}

export const books: Book[] = [
    {
        itemId: 0,
        bookId: 0,
        inventorySerial: "ICF-00001",
        title: "Linux Basics for Hackers",
        author: "OccupyTheWeb",
        isbn: "9781593278557",
        year: 2019,
        pageCount: 211,
        edition: "1st",
        isAvailable: true,
        currentHolder: null
    }, {
        itemId: 1,
        bookId: 0,
        inventorySerial: "ICF-00002",
        title: "Linux Basics for Hackers",
        author: "OccupyTheWeb",
        isbn: "9781593278557",
        year: 2019,
        pageCount: 211,
        edition: "1st",
        isAvailable: false,
        currentHolder: "Tyler Durden"
    }, {
        itemId: 2,
        bookId: 0,
        inventorySerial: "ICF-00003",
        title: "Linux Basics for Hackers",
        author: "OccupyTheWeb",
        isbn: "9781593278557",
        year: 2019,
        pageCount: 211,
        edition: "1st",
        isAvailable: false,
        currentHolder: "Margot Robbie"
    }
]

export interface EquipmentGroup {
    equipmentId: number
    name: string,
    manufacturer: string,
    features: string[],
    type: string,
    description: string | null,
    numAvailable: number,
    numTotal: number
}

export const equipmentGroups: EquipmentGroup[] = [
    {
        equipmentId: 0,
        name: "Raspberry Pi 2 Kit",
        manufacturer: "Raspberry Pi Foundation",
        features: ["Bluetooth LE", "Wi-Fi 2.4GHz"],
        type: "Computer",
        description: "A single-board computer (SBC) running on ARM 64-bit architecture. Includes a case, small monitor built into the case, and a USB wireless keyboard with "
            + "integrated touchpad for mouse use.",
        numAvailable: 4,
        numTotal: 7
    }, {
        equipmentId: 1,
        name: "ALFA USB Wi-Fi 802.11ax Network Adapter",
        manufacturer: "ALFA",
        features: ["Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "Wi-Fi 6 GHz", "802.11a", "802.11b", "802.11g", "802.11n", "802.11ac", "802.11ax", "USB 3.0"],
        type: "Network Card",
        description: "A USB 3.0 network adapter for Wi-Fi 6E (802.11ax).",
        numAvailable: 2,
        numTotal: 2
    }, {
        equipmentId: 2,
        name: "Work Laptop",
        manufacturer: "Dell",
        features: ["Wi-Fi 2.4 GHz", "USB 3.0", "Camera"],
        type: "Computer",
        description: "A laptop running Ubuntu 22.14 LTS.",
        numAvailable: 1,
        numTotal: 1
    }
]

export interface Equipment {
    itemId: number,
    equipmentId: number,
    inventorySerial: string,
    name: string,
    manufacturer: string,
    features: string[],
    type: string,
    description: string | null,
    isAvailable: boolean,
    currentHolder: string | null
}

export const equipment: Equipment[] = [
    {
        itemId: 3,
        equipmentId: 1,
        inventorySerial: "ICF-00004",
        name: "ALFA USB Wi-Fi 802.11ax Network Adapter",
        manufacturer: "ALFA",
        features: ["Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "Wi-Fi 6 GHz", "802.11a", "802.11b", "802.11g", "802.11n", "802.11ac", "802.11ax", "USB 3.0"],
        type: "Network Card",
        description: "A USB 3.0 network adapter for Wi-Fi 6E (802.11ax).",
        isAvailable: true,
        currentHolder: null
    }, {
        itemId: 4,
        equipmentId: 1,
        inventorySerial: "ICF-00005",
        name: "ALFA USB Wi-Fi 802.11ax Network Adapter",
        manufacturer: "ALFA",
        features: ["Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "Wi-Fi 6 GHz", "802.11a", "802.11b", "802.11g", "802.11n", "802.11ac", "802.11ax", "USB 3.0"],
        type: "Network Card",
        description: "A USB 3.0 network adapter for Wi-Fi 6E (802.11ax).",
        isAvailable: true,
        currentHolder: null
    }
]

interface Address {
    type: string,
    address: string
}

export interface DeviceGroup {
    deviceId: number,
    name: string,
    manufacturer: string,
    type: string,
    features: string[],
    model: string | null,
    version: string | null,
    notes: string | null,
    addresses: Address[] | null,
    numAvailable: number,
    numTotal: number
}

export const deviceGroups: DeviceGroup[] = [
    {
        deviceId: 0,
        name: "YI 1080p Home Camera",
        manufacturer: "YI",
        type: "Camera",
        features: ["Camera", "Wi-Fi 2.4 GHz", "Motion Sensing"],
        model: "1080p Home Camera",
        version: null,
        notes: null,
        addresses: null,
        numAvailable: 4,
        numTotal: 5
    }, {
        deviceId: 1,
        name: "Ring Doorbell",
        manufacturer: "Ring",
        type: "Camera",
        features: ["Camera", "Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "Motion Sensing"],
        model: "1080p HD Video",
        version: null,
        notes: null,
        addresses: null,
        numAvailable: 1,
        numTotal: 1
    }, {
        deviceId: 2,
        name: "Google Nest Learning Thermostat",
        manufacturer: "Google",
        type: "Thermostat",
        features: ["Camera", "Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "802.11b", "802.11g", "802.11n", "802.15.4", "Bluetooth LE"],
        model: "Nest Learning Thermostat",
        version: "3rd Gen",
        notes: null,
        addresses: null,
        numAvailable: 0,
        numTotal: 1
    }
]

export interface Device {
    itemId: number,
    deviceId: number,
    inventorySerial: string,
    name: string,
    manufacturer: string,
    type: string,
    features: string[],
    model: string | null,
    version: string | null,
    notes: string | null,
    addresses: Address[] | null,
    isAvailable: boolean,
    currentHolder: string | null
}

export const devices: Device[] = [
    {
        itemId: 5,
        deviceId: 0,
        inventorySerial: "ICF-00006",
        name: "YI 1080p Home Camera",
        manufacturer: "YI",
        type: "Camera",
        features: ["Camera", "Wi-Fi 2.4 GHz", "Motion Sensing"],
        model: "1080p Home Camera",
        version: null,
        notes: null,
        addresses: null,
        isAvailable: true,
        currentHolder: null
    }, {
        itemId: 6,
        deviceId: 0,
        inventorySerial: "ICF-00007",
        name: "YI 1080p Home Camera",
        manufacturer: "YI",
        type: "Camera",
        features: ["Camera", "Wi-Fi 2.4 GHz", "Motion Sensing"],
        model: "1080p Home Camera",
        version: null,
        notes: null,
        addresses: null,
        isAvailable: true,
        currentHolder: null
    }, {
        itemId: 7,
        deviceId: 0,
        inventorySerial: "ICF-00008",
        name: "YI 1080p Home Camera",
        manufacturer: "YI",
        type: "Camera",
        features: ["Camera", "Wi-Fi 2.4 GHz", "Motion Sensing"],
        model: "1080p Home Camera",
        version: null,
        notes: null,
        addresses: null,
        isAvailable: false,
        currentHolder: "John Smith"
    }
]

export interface IO_CableGroup {
    cableId: number,
    type: string,
    version: string | null,
    length: number,
    usbConnections: string[] | null,
    voltageOutput: number | null,
    milliamperageOutput: number | null,
    numAvailable: number,
    numTotal: number
}

export const cableGroups: IO_CableGroup[] = [
    {
        cableId: 0,
        type: "Power",
        version: null,
        length: 12,
        usbConnections: null,
        voltageOutput: 5,
        milliamperageOutput: 1400,
        numAvailable: 5,
        numTotal: 5
    }, {
        cableId: 1,
        type: "Ethernet",
        version: "5e",
        length: 36,
        usbConnections: null,
        voltageOutput: null,
        milliamperageOutput: null,
        numAvailable: 10,
        numTotal: 10
    }, {
        cableId: 2,
        type: "Lightning",
        version: null,
        length: 36,
        usbConnections: null,
        voltageOutput: null,
        milliamperageOutput: null,
        numAvailable: 2,
        numTotal: 2
    }
]

export interface IO_Cable {
    itemId: number,
    cableId: number,
    inventorySerial: string,
    type: string,
    version: string | null,
    length: number,
    usbConnections: string[] | null,
    voltageOutput: number | null,
    milliamperageOutput: number | null,
    isAvailable: boolean,
    currentHolder: string | null,
    description: string | null
}

export const cables: IO_Cable[] = [
    {
        itemId: 8,
        cableId: 0,
        inventorySerial: "ICF-00009",
        type: "Power",
        version: null,
        length: 12,
        usbConnections: null,
        voltageOutput: 5,
        milliamperageOutput: 1400,
        isAvailable: true,
        currentHolder: null,
        description: ""
    }, {
        itemId: 9,
        cableId: 0,
        inventorySerial: "ICF-00010",
        type: "Power",
        version: null,
        length: 12,
        usbConnections: null,
        voltageOutput: 5,
        milliamperageOutput: 1400,
        isAvailable: true,
        currentHolder: null,
        description: ""
    }, {
        itemId: 10,
        cableId: 0,
        inventorySerial: "ICF-00011",
        type: "Power",
        version: null,
        length: 12,
        usbConnections: null,
        voltageOutput: 5,
        milliamperageOutput: 1400,
        isAvailable: true,
        currentHolder: null,
        description: ""
    }
]

export const inventory = { Book: books, Equipment: equipment, Device: devices, Cable: cables }