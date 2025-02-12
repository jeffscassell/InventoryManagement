import { Link, useNavigate } from 'react-router-dom'
import { jwtDecode } from 'jwt-decode'

import useAuthorization from '../hooks/useAuthorization'
import useLogout from "../hooks/useLogout"
import { AccessToken } from '../types'
import { TimeUtilities as utils } from '../utils'



export default function Banner() {

    const logout = useLogout()
    const navigate = useNavigate()
    const { authorization } = useAuthorization()
    const isLoggedIn = authorization?.accessToken ? true : false

    let firstName, lastName
    let isAdmin = false

    if (isLoggedIn) {
        const token: AccessToken = jwtDecode(authorization.accessToken)
        firstName = token.user.firstName
        lastName = token.user.lastName
        isAdmin = token.user.isAdmin
    }

    async function signOut() {
        await logout()
        navigate("/login")
    }



    return (
        <div id="banner-area">
            <div id="banner-image">
                <Link to="/"><img src="/banner.png" /></Link>
            </div>

            <div id="banner-profile">
                {isAdmin
                    ? <>
                        <span className="admin">Administrator</span>
                        <br />
                    </>
                    :
                    <br />
                }

                {isLoggedIn &&
                    <>
                        <Link to="/profile">{firstName} {lastName}</Link>
                        <br />
                    </>
                }

                {utils.getCurrentDate()}

                {isLoggedIn &&
                    <>
                        <br />
                        <button
                            className="button" type="button" onMouseUp={signOut}
                            style={{ marginTop: "25px" }}
                            >
                            Logout
                        </button>
                    </>
                }
                <br />
            </div>
        </div>
    )
}
