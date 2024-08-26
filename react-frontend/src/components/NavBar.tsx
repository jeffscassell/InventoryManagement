import React from 'react'
import { Link } from "react-router-dom"



export default function NavBar() {
    return (
        <div className="nav-bar">
            <Link to="/">Home</Link>
            <Link to="/inventory">Inventory</Link>
            <Link to="/admin">Admin</Link>
            <Link to="/history">History</Link>
            <Link to="/logout">Logout</Link>
        </div>
    )
}
