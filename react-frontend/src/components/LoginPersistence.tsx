import React from 'react'
import { Outlet } from 'react-router-dom'

import useAuthorization from '../hooks/useAuthorization'
import useRefreshToken from '../hooks/useRefreshToken'



export default function LoginPersistence() {

    const { authorization } = useAuthorization()
    const [isLoading, setIsLoading] = React.useState(true)
    const refresh = useRefreshToken()

    React.useEffect(() => {
        async function verifyRefreshToken() {
            try {
                await refresh()
            } catch (error) {
                console.error(error)
            } finally {
                setIsLoading(false)
            }
        }

        // only run when we lack an access token (e.g., page is refreshed)
        !authorization?.accessToken ? verifyRefreshToken() : setIsLoading(false)
    }, [])



    return (
        <>
            {isLoading
                ? <p>Loading...</p>
                : <Outlet />
            }
        </>
    )
}
