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

export enum ItemType {
    BOOK = "Books",
    DEVICE = "Devices",
    EQUIPMENT = "Equipment",
    CABLE = "Cables"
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