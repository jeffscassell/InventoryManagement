export interface BookGroup {
    bookId: string,
    title: string,
    authors: string[],
    isbn: string,
    edition: string | null,
    year: string | null,
    pageCount: string | null,
    numAvailable: string,
    numTotal: string,
    inventorySerials: string[]
}

export const bookGroups: BookGroup[] = [
    {
        bookId: "0",
        title: "Linux Basics for Hackers",
        authors: ["OccupyTheWeb"],
        isbn: "9781593278557",
        year: "2019",
        pageCount: "211",
        edition: "1st",
        numAvailable: "1",
        numTotal: "3",
        inventorySerials: ["ICF-00001", "ICF-00002", "ICF-00003"]
    }, {
        bookId: "1",
        title: "Hacking APIs",
        authors: ["Corey Ball"],
        isbn: "9781718502444",
        year: "2022",
        pageCount: "333",
        edition: "1st",
        numAvailable: "0",
        numTotal: "1",
        inventorySerials: ["ICF-00012"]
    }, {
        bookId: "2",
        title: "C Programming Language",
        authors: ["Brian Kernighan", "Dennis Ritchie"],
        isbn: "9780131103627",
        year: "1988",
        pageCount: "279",
        edition: "2nd",
        numAvailable: "1",
        numTotal: "1",
        inventorySerials: ["ICF-00013"]
    }
]

export interface Book {
    itemId: string,
    bookId: string,
    inventorySerial: string,
    title: string,
    authors: string[],
    isbn: string,
    edition: string | null,
    year: string | null,
    pageCount: string | null,
    isAvailable: boolean,
    currentHolder: string | null
}

export const books: Book[] = [
    {
        itemId: "0",
        bookId: "0",
        inventorySerial: "ICF-00001",
        title: "Linux Basics for Hackers",
        authors: ["OccupyTheWeb"],
        isbn: "9781593278557",
        year: "2019",
        pageCount: "211",
        edition: "1st",
        isAvailable: true,
        currentHolder: null
    }, {
        itemId: "1",
        bookId: "0",
        inventorySerial: "ICF-00002",
        title: "Linux Basics for Hackers",
        authors: ["OccupyTheWeb"],
        isbn: "9781593278557",
        year: "2019",
        pageCount: "211",
        edition: "1st",
        isAvailable: false,
        currentHolder: "Tyler Durden"
    }, {
        itemId: "2",
        bookId: "0",
        inventorySerial: "ICF-00003",
        title: "Linux Basics for Hackers",
        authors: ["OccupyTheWeb"],
        isbn: "9781593278557",
        year: "2019",
        pageCount: "211",
        edition: "1st",
        isAvailable: false,
        currentHolder: "Margot Robbie"
    }
]

interface Address {
    type: string,
    address: string
}

export interface DeviceGroup {
    deviceId: string,
    name: string,
    manufacturer: string,
    type: string,
    features: string[],
    model: string | null,
    version: string | null,
    addresses: Address[] | null,
    numAvailable: string,
    numTotal: string,
    inventorySerials: string[]
}

export const deviceGroups: DeviceGroup[] = [
    {
        deviceId: "0",
        name: "YI 1080p Home Camera",
        manufacturer: "YI",
        type: "Camera",
        features: ["Camera", "Wi-Fi 2.4 GHz", "Motion Sensing"],
        model: "1080p Home Camera",
        version: null,
        addresses: null,
        numAvailable: "4",
        numTotal: "5",
        inventorySerials: ["ICF-00006", "ICF-00007", "ICF-00008"]
    }, {
        deviceId: "1",
        name: "Ring Doorbell",
        manufacturer: "Ring",
        type: "Camera",
        features: ["Camera", "Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "Motion Sensing"],
        model: "1080p HD Video",
        version: null,
        addresses: null,
        numAvailable: "1",
        numTotal: "1",
        inventorySerials: ["ICF-00018"]
    }, {
        deviceId: "2",
        name: "Google Nest Learning Thermostat",
        manufacturer: "Google",
        type: "Thermostat",
        features: ["Camera", "Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "802.11b", "802.11g", "802.11n", "802.15.4", "Bluetooth LE"],
        model: "Nest Learning Thermostat",
        version: "3rd Gen",
        addresses: null,
        numAvailable: "0",
        numTotal: "1",
        inventorySerials: ["ICF-00019"]
    }
]

export interface Device {
    itemId: string,
    deviceId: string,
    inventorySerial: string,
    name: string,
    manufacturer: string,
    type: string,
    features: string[],
    model: string | null,
    version: string | null,
    addresses: Address[] | null,
    isAvailable: boolean,
    currentHolder: string | null
}

export const devices: Device[] = [
    {
        itemId: "5",
        deviceId: "0",
        inventorySerial: "ICF-00006",
        name: "YI 1080p Home Camera",
        manufacturer: "YI",
        type: "Camera",
        features: ["Camera", "Wi-Fi 2.4 GHz", "Motion Sensing"],
        model: "1080p Home Camera",
        version: null,
        addresses: null,
        isAvailable: true,
        currentHolder: null
    }, {
        itemId: "6",
        deviceId: "0",
        inventorySerial: "ICF-00007",
        name: "YI 1080p Home Camera",
        manufacturer: "YI",
        type: "Camera",
        features: ["Camera", "Wi-Fi 2.4 GHz", "Motion Sensing"],
        model: "1080p Home Camera",
        version: null,
        addresses: null,
        isAvailable: true,
        currentHolder: null
    }, {
        itemId: "7",
        deviceId: "0",
        inventorySerial: "ICF-00008",
        name: "YI 1080p Home Camera",
        manufacturer: "YI",
        type: "Camera",
        features: ["Camera", "Wi-Fi 2.4 GHz", "Motion Sensing"],
        model: "1080p Home Camera",
        version: null,
        addresses: null,
        isAvailable: false,
        currentHolder: "John Smith"
    }
]

export interface EquipmentGroup {
    equipmentId: string
    name: string,
    manufacturer: string,
    features: string[],
    type: string,
    numAvailable: string,
    numTotal: string,
    inventorySerials: string[]
}

export const equipmentGroups: EquipmentGroup[] = [
    {
        equipmentId: "0",
        name: "Raspberry Pi 2 Kit",
        manufacturer: "Raspberry Pi Foundation",
        features: ["Bluetooth LE", "Wi-Fi 2.4GHz"],
        type: "Computer",
        numAvailable: "4",
        numTotal: "7",
        inventorySerials: ["ICF-00014", "ICF-00015", "ICF-00016"]
    }, {
        equipmentId: "1",
        name: "ALFA USB Wi-Fi 802.11ax Network Adapter",
        manufacturer: "ALFA",
        features: ["Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "Wi-Fi 6 GHz", "802.11a", "802.11b", "802.11g", "802.11n", "802.11ac", "802.11ax", "USB 3.0"],
        type: "Network Card",
        numAvailable: "2",
        numTotal: "2",
        inventorySerials: ["ICF-00004", "ICF-00005"]
    }, {
        equipmentId: "2",
        name: "Work Laptop",
        manufacturer: "Dell",
        features: ["Wi-Fi 2.4 GHz", "USB 3.0", "Camera"],
        type: "Computer",
        numAvailable: "1",
        numTotal: "1",
        inventorySerials: ["ICF-00017"]
    }
]

export interface Equipment {
    itemId: string,
    equipmentId: string,
    inventorySerial: string,
    name: string,
    manufacturer: string,
    features: string[],
    type: string,
    isAvailable: boolean,
    currentHolder: string | null
}

export const equipment: Equipment[] = [
    {
        itemId: "3",
        equipmentId: "1",
        inventorySerial: "ICF-00004",
        name: "ALFA USB Wi-Fi 802.11ax Network Adapter",
        manufacturer: "ALFA",
        features: ["Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "Wi-Fi 6 GHz", "802.11a", "802.11b", "802.11g", "802.11n", "802.11ac", "802.11ax", "USB 3.0"],
        type: "Network Card",
        isAvailable: true,
        currentHolder: null
    }, {
        itemId: "4",
        equipmentId: "1",
        inventorySerial: "ICF-00005",
        name: "ALFA USB Wi-Fi 802.11ax Network Adapter",
        manufacturer: "ALFA",
        features: ["Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "Wi-Fi 6 GHz", "802.11a", "802.11b", "802.11g", "802.11n", "802.11ac", "802.11ax", "USB 3.0"],
        type: "Network Card",
        isAvailable: true,
        currentHolder: null
    }
]

export interface IO_CableGroup {
    cableId: string,
    type: string,
    version: string | null,
    length: string,
    usbConnectorA: string | null,
    usbConnectorB: string | null,
    outputVolts: string | null,
    outputMilliamps: string | null,
    numAvailable: string,
    numTotal: string,
    inventorySerials: string[]
}

export const cableGroups: IO_CableGroup[] = [
    {
        cableId: "0",
        type: "Power",
        version: null,
        length: "12",
        usbConnectorA: null,
        usbConnectorB: null,
        outputVolts: "5",
        outputMilliamps: "1400",
        numAvailable: "5",
        numTotal: "5",
        inventorySerials: ["ICF-00009", "ICF-00010", "ICF-00011"]
    }, {
        cableId: "1",
        type: "Ethernet",
        version: "5e",
        length: "36",
        usbConnectorA: null,
        usbConnectorB: null,
        outputVolts: null,
        outputMilliamps: null,
        numAvailable: "10",
        numTotal: "10",
        inventorySerials: ["ICF-00020", "ICF-00021", "ICF-00022"]
    }, {
        cableId: "2",
        type: "Lightning",
        version: null,
        length: "36",
        usbConnectorA: null,
        usbConnectorB: null,
        outputVolts: null,
        outputMilliamps: null,
        numAvailable: "2",
        numTotal: "2",
        inventorySerials: ["ICF-00023", "ICF-00024", "ICF-00025"]
    }
]

export interface IO_Cable {
    itemId: string,
    cableId: string,
    inventorySerial: string,
    type: string,
    version: string | null,
    length: string,
    usbConnectorA: string | null,
    usbConnectorB: string | null,
    outputVolts: string | null,
    outputMilliamps: string | null,
    isAvailable: boolean,
    currentHolder: string | null
}

export const cables: IO_Cable[] = [
    {
        itemId: "8",
        cableId: "0",
        inventorySerial: "ICF-00009",
        type: "Power",
        version: null,
        length: "12",
        usbConnectorA: null,
        usbConnectorB: null,
        outputVolts: "5",
        outputMilliamps: "1400",
        isAvailable: true,
        currentHolder: null
    }, {
        itemId: "9",
        cableId: "0",
        inventorySerial: "ICF-00010",
        type: "Power",
        version: null,
        length: "12",
        usbConnectorA: null,
        usbConnectorB: null,
        outputVolts: "5",
        outputMilliamps: "1400",
        isAvailable: true,
        currentHolder: null
    }, {
        itemId: "10",
        cableId: "0",
        inventorySerial: "ICF-00011",
        type: "Power",
        version: null,
        length: "12",
        usbConnectorA: null,
        usbConnectorB: null,
        outputVolts: "5",
        outputMilliamps: "1400",
        isAvailable: true,
        currentHolder: null
    }
]

export const inventory = { Book: books, Equipment: equipment, Device: devices, Cable: cables }
export const sampleInventoryGroupsData = { books: bookGroups, equipment: equipmentGroups, devices: deviceGroups, cables: cableGroups }