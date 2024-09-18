import React from 'react'

import { AuthorizationObject } from "../types"



//! TYPESCRIPT WHY ARE YOU LIKE THIS
// typescript is being weird about accepting React.FC (functional component) alone as a type,
// so this is required to shut up type checking
interface AuthChildren {
    children: React.ReactNode
}

interface AuthContextType {
    authorization: AuthorizationObject,
    setAuthorization: React.Dispatch<React.SetStateAction<AuthorizationObject>>
}



// create context for other components to use
export const AuthorizationContext = React.createContext<AuthContextType>({}) // TODO figure out how to fix this type checking error...


// provide the context to sub-components (children) wrapped by this component
export function AuthorizationProvider({ children }: AuthChildren) {
    const emptyAuthorizationObject: AuthorizationObject = {
        email: "",
        firstName: "",
        lastName: "",
        phone: "",
        accessToken: ""
    }
    const [authorization, setAuthorization] = React.useState<AuthorizationObject>(emptyAuthorizationObject)


    
    return (
        <>
            <AuthorizationContext.Provider value={{ authorization, setAuthorization }}>
                {children}
            </AuthorizationContext.Provider>
        </>
    )
}



export default AuthorizationContext