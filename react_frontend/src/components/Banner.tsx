import { Link } from 'react-router-dom'
import { jwtDecode } from 'jwt-decode'

import useAuthorization from '../hooks/useAuthorization'
import { AccessToken } from '../types'
import { TimeUtilities as utils } from '../utils'



export default function Banner() {

    const { authorization } = useAuthorization()

    let firstName, lastName, isAdmin

    if (authorization?.accessToken) {
        const token: AccessToken = jwtDecode(authorization.accessToken)
        firstName = token.user.firstName
        lastName = token.user.lastName
        isAdmin = token.user.isAdmin
    }



    // TODO replace date with current one after development
    return (
        <div>
            { authorization?.accessToken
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
