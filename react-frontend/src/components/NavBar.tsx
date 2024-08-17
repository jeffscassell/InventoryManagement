import React from "react"
import NavButton from "./NavButton.tsx"


// insert expected props template

export default function NavBar() {
    // check if user is logged in

    const [isLoggedIn, setIsLoggedIn] = React.useState<boolean>(false)

    return (
        <div className="NavBar">
            <NavButton value="Dashboard" />
            <NavButton value="" />
        </div>
    )
}