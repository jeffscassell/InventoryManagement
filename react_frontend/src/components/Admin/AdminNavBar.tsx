import { NavLink, useLocation } from "react-router-dom"



export default function AdminNavBar() {

    return (
        <div className="navbar-admin">
            <NavLink to="/admin" end className={({ isActive }) => isActive ? "navbar-admin-active" : "navbar-admin-option"}>Check-In Inventory</NavLink>
            <br />

            <div style={{ marginLeft: "15px" }}>
                <NavLink to="/admin/add-book" className={({ isActive }) => isActive ? "navbar-admin-active" : "navbar-admin-option"}>Add Book</NavLink>
                <br />
                <NavLink to="/admin/add-device" className={({ isActive }) => isActive ? "navbar-admin-active" : "navbar-admin-option"}>Add Device</NavLink>
                <br />
                <NavLink to="/admin/add-equipment" className={({ isActive }) => isActive ? "navbar-admin-active" : "navbar-admin-option"}>Add Equipment</NavLink>
                <br />
                <NavLink to="/admin/add-cable" className={({ isActive }) => isActive ? "navbar-admin-active" : "navbar-admin-option"}>Add Cable</NavLink>
                <br />
            </div>

            <NavLink to="/admin/edit-inventory" className={({ isActive }) => isActive ? "navbar-admin-active" : "navbar-admin-option"}>Edit Inventory</NavLink>
            <br />
            <NavLink to="/admin/manage-users" className={({ isActive }) => isActive ? "navbar-admin-active" : "navbar-admin-option"}>Manage Users</NavLink>
            <br />
        </div>
    )
}