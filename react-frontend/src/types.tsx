export interface UserAuthentication {
    email: string,
    accessToken: string
}

export interface User {
    userId: number,
    email: string,
    firstName: string,
    lastName: string,
    phone: string,
    isAdmin: boolean,
    isFrozen: boolean
}

export interface AccessToken {
    firstName: string,
    lastName: string,
    phone: string,
    isAdmin: boolean
}

export interface Feature {
    name: string,
    checked: boolean
}



export interface Record {
    recordId: number,
    name: string,
    inventorySerial: string,
    inventoryType: string,
    dateCheckedOut: Date,
    dateDue: Date,
    dateCheckedIn: Date | null
}

export interface Book {
    itemId: number,
    inventory_Serial: string,
    bookId: number,
    name: string,
    author: string | string[],
    isbn: string,
    edition: string | null,
    year: number | null,
    pageCount: number | null
}
export interface Equipment {
    itemId: number,
    inventory_Serial: string,
    equipmentId: number,
    name: string,
    manufacturer: string,
    features: string[],
    type: string,
    description: string | null
}

export interface Device {
    itemId: number,
    inventory_Serial: string,
    deviceId: number,
    name: string,
    manufacturer: string,
    type: string,
    features: string[],
    model: string | null,
    modelYear: number,
    version: string | null,
    notes: string | null,
    addresses: Address[] | null,
    networkProtocols: string[] | null
}

interface Address {
    type: string,
    address: string
}

export interface IO_Cable {
    itemId: number,
    inventory_Serial: string,
    cableId: number,
    name: string,
    version: string | null,
    length: number,
    usbConnections: string[] | null,
    voltageOutput: number | null,
    milliamperageOutput: number | null,
    description: string | null
}

export interface IO_CableCols {
    inventory_Serial: string,
    cable_type: string,
    cable_length: number,
    cable_version: string | null,
    cable_description: string | null,
    inventory_location: string
}
export interface InventoryCols {
    inventory_Serial: string,
    inventory_displayName: string,
    inventory_type_displayName: string,
    inventory_location: string,
    quantity: number
}

export interface EquipmentCols {
    inventory_Serial: string,
    equipment_name: string,
    equipment_description: string | null,
    equipment_type: string,
    equipment_manufacturer: string,
    inventory_location: string
}
export interface DeviceCols {
    inventory_Serial: string,
    device_name: string,
    device_model: string | null,
    device_version: string | null,
    device_manufacturer: string,
    device_type: string,
    inventory_location: string
}

export interface BookCols {
    inventory_Serial: string,
    book_title: string,
    book_author: string | string[],
    book_edition: string | null,
    book_publishYear: number | null,
    book_pageCount: number | null,
    book_isbn: string,
    inventory_location: string
}