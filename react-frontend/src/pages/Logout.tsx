import React from 'react'
import { Navigate } from 'react-router-dom'

import useAuthorization from '../hooks/useAuthorization'
// import useLogout from '../hooks/useLogout'


export default function Logout() {

    const { setAuthorization } = useAuthorization()
    // const logout = useLogout()

    // necessary to useEffect so that state can update correctly (avoid conflict with AuthorizationProvider component)
    React.useEffect(() => {
        
        // async function doLogout() {
        //     await logout()
        // }

        // doLogout()

        // TODO remove after development
        setAuthorization({ email: "", firstName: "", lastName: "", phone: "", accessToken: "" })
    }, [])



    return <Navigate to="/login" />
}
