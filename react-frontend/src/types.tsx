export interface UserAuthentication {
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
    user: {
        id: string,
        email: string,
        firstName: string,
        lastName: string,
        phone: string,
        isAdmin: boolean,
        isFrozen: boolean
    },
    exp: string,
    iat: string,
    sub: string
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