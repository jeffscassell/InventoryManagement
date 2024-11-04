export interface UserAuthentication {
    accessToken: string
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
    id: number,
    name: string,
    inventorySerial: string,
    inventoryType: string,
    dateCheckedOut: Date,
    dateDue: Date,
    dateCheckedIn: Date | null
}