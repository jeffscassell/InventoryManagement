import React from 'react'

import { UserAuthentication } from "../types"



// typescript is being weird about accepting React.FC (functional component) alone as a type,
// so this is required to shut up type checking
interface AuthChildren {
    children: React.ReactNode
}

interface AuthContextType {
    authorization: UserAuthentication,
    setAuthorization: React.Dispatch<React.SetStateAction<UserAuthentication>>
}



// create *empty*, not-functional-yet context for other components to use
export const AuthorizationContext = React.createContext<AuthContextType>({
    authorization: { accessToken: "" },
    setAuthorization: () => {}
})


// component to provide the context to sub-components (children) wrapped by this one
export function AuthorizationProvider({ children }: AuthChildren) {

    // create the variable and function that the context will use
    const [authorization, setAuthorization] = React.useState<UserAuthentication>({ accessToken: "" })

    
    // fill the context and distribute it
    return (
        <>
            <AuthorizationContext.Provider value={{ authorization, setAuthorization }}>
                {children}
            </AuthorizationContext.Provider>
        </>
    )
}



export default AuthorizationContext