import React from 'react'
import { Navigate } from 'react-router-dom'

import { AuthorizationContext } from '../components/AuthorizationProvider'



export default function Logout() {

    const { setAuthorization } = React.useContext(AuthorizationContext)

    // TODO implement with API
    // TODO fix infinite nesting update loop

    // necessary to useEffect so that state can update correctly (avoid conflict with AuthorizationProvider component)
    React.useEffect(() => {
        setAuthorization({ email: "", firstName: "", lastName: "", phone: "", accessToken: "" })
    }, [])



    return <Navigate to="/login" />
}
