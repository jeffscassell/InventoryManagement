import React from 'react'
import { jwtDecode } from 'jwt-decode'

import useAuthorization from '../hooks/useAuthorization'
import { AccessToken } from '../types'
import { TimeUtilities as utils } from '../utils'
import { Link } from 'react-router-dom'



export default function Banner() {

    const { authorization } = useAuthorization()

    let firstName, lastName, isAdmin

    if (authorization?.email) {
        const token: AccessToken = jwtDecode(authorization.accessToken)
        firstName = token.firstName
        lastName = token.lastName
        isAdmin = token.isAdmin
    }



    // TODO replace date with current one after development
    return (
        <div>
            { authorization?.email
                ? isAdmin
                    ? <>
                        <span style={{ color: "red" }}>Administrator</span>
                        <br />
                        <Link to="/profile">{firstName} {lastName}</Link>
                        <br />
                    </>
                    :
                    <>
                        <span>User</span>
                        <br />
                        <Link to="/profile">{firstName} {lastName}</Link>
                        <br />
                    </>
                : ""
            }

            {utils.getDate(utils.sampleDate)}
            <br />

            <img src="/banner.png" />
        </div>
    )
}
