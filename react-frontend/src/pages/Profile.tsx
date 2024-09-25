import React from 'react'
import { jwtDecode } from 'jwt-decode'

import useAuthorization from '../hooks/useAuthorization'
import { AccessToken } from '../types'



export default function Profile() {

    // user info
    const { authorization } = useAuthorization()
    const { email, accessToken } = authorization
    const { firstName, lastName, phone, isAdmin }: AccessToken = jwtDecode(accessToken)



    // TODO add change password link
    // TODO add change phone number link

    return (
        <div>
            Name: {lastName}, {firstName}
            <br />

            Role: {isAdmin
                ? <span style={{ color: "red" }}>Administrator</span>
                : <span>User</span>
            }
            <br />

            Email: {email}
            <br />

            Phone Number: {phone}
        </div>
    )
}
