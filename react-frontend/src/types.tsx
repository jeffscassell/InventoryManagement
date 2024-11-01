export interface UserAuthentication {
    email: string,
    accessToken: string
}

export interface User {
    userId: string,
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