export interface AuthorizationObject {
    email: string,  // TODO in place of username -- bad practice?
    firstName: string,
    lastName: string,
    phone: string,
    accessToken: string
}

export interface JwtToken {
    isAdmin: boolean
}
