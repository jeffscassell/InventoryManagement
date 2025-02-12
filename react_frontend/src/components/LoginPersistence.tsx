import React from 'react'
import { Outlet, useLocation, useNavigate } from 'react-router-dom'

import useAuthorization from '../hooks/useAuthorization'
import useRefreshToken from '../hooks/useRefreshToken'



export default function LoginPersistence() {

    const { authorization } = useAuthorization()
    const refresh = useRefreshToken()
    const location = useLocation()
    const navigate = useNavigate()

    const [isLoading, setIsLoading] = React.useState(true)

    
    React.useEffect(() => {
        // only run when we lack an access token (e.g., page is refreshed)
        !authorization?.accessToken ? verifyRefreshToken() : setIsLoading(false)
    }, [])


    async function verifyRefreshToken() {
        try {
            await refresh()
        } catch (error) {
            console.error(error)

            navigate(
                "/login",
                {
                    state: { from: location },
                    replace: true
                }
            )
        } finally {
            setIsLoading(false)
        }
    }


    return (
        <>
            {isLoading
                ? <p>Loading...</p>
                : <Outlet />
            }
        </>
    )
}
