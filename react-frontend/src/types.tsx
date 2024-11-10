export interface UserAuthentication {
    accessToken: string
}

export interface Address {
    type: string,
    value: string
}

export interface User {
    id: string,
    email: string,
    firstName: string,
    lastName: string,
    phone: string,
    isAdmin: boolean,
    isFrozen: boolean
}

export interface AccessToken {
    user: User,
    exp: string,
    iat: string,
    sub: string
}

export interface Feature {
    name: string,
    checked: boolean
}

export enum ItemTypes {
    BOOK = "Books",
    DEVICE = "Devices",
    EQUIPMENT = "Equipment",
    CABLE = "Cables"
}

export enum AddressTypes {
    IPV4 = "IPv4",
    IPV6 = "IPv6",
    MAC = "MAC"
}

export interface Record {
    id: string,
    userId: string,
    name: string,
    inventorySerial: string,
    itemType: string,
    dateCheckedOut: string,
    dateDue: string,
    dateCheckedIn: string | null,
    daysRemaining: number | null
}

export type InventoryItem = Book | Device | Equipment | Cable
export type ItemGroup = BookGroup | DeviceGroup | EquipmentGroup | CableGroup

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

export interface Device {
    itemId: string,
    deviceId: string,
    inventorySerial: string,
    name: string,
    manufacturer: string,
    type: string,
    features: string[] | null,
    model: string | null,
    version: string | null,
    addresses: Address[] | null,
    isAvailable: boolean,
    currentHolder: string | null
}

export interface DeviceGroup {
    deviceId: string,
    name: string,
    manufacturer: string,
    type: string,
    features: string[] | null,
    model: string | null,
    version: string | null,
    addresses: Address[] | null,
    numAvailable: string,
    numTotal: string,
    inventorySerials: string[]
}

export interface Equipment {
    itemId: string,
    equipmentId: string,
    inventorySerial: string,
    name: string,
    manufacturer: string,
    features: string[] | null,
    type: string,
    isAvailable: boolean,
    currentHolder: string | null
}

export interface EquipmentGroup {
    equipmentId: string
    name: string,
    manufacturer: string,
    features: string[] | null,
    type: string,
    numAvailable: string,
    numTotal: string,
    inventorySerials: string[]
}

export interface Cable {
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

export interface CableGroup {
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