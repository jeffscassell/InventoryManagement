import { jwtDecode } from 'jwt-decode'

import useAuthorization from '../hooks/useAuthorization'
import { AccessToken } from '../types'



export default function Profile() {

    // user info
    const { authorization } = useAuthorization()
    const { accessToken } = authorization
    const { user: { firstName, lastName, email, phone, isAdmin }}: AccessToken = jwtDecode(accessToken)



    // TODO add change password link
    // TODO add change phone number link

    return (
        <div id="profile">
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
