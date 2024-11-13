import { NavLink } from "react-router-dom"



export default function AdminNavBar() {

    return (
        <div className="admin-nav-bar">
            <NavLink to="/admin" end className={({ isActive }) => isActive ? "nav-current" : ""}>Check-In Inventory</NavLink>
            <br />

            <div className="nav-list">
                {/* <span style={{ fontWeight: "bold" }}>Add Inventory</span>
                <br /> */}
                <NavLink to="/admin/add-book" className={({ isActive }) => isActive ? "nav-current" : ""}>Add Book</NavLink>
                <br />
                <NavLink to="/admin/add-device" className={({ isActive }) => isActive ? "nav-current" : ""}>Add Device</NavLink>
                <br />
                <NavLink to="/admin/add-io-cable" className={({ isActive }) => isActive ? "nav-current" : ""}>Add IO Cable</NavLink>
                <br />
                <NavLink to="/admin/add-equipment" className={({ isActive }) => isActive ? "nav-current" : ""}>Add Equipment</NavLink>
                <br />
            </div>
            
            {/* <NavLink to="/admin/manage-inventory" className={({ isActive }) => isActive? "nav-current" : ""}>Manage Inventory</NavLink>
            <br /> */}

            <NavLink to="/admin/edit-inventory" className={({ isActive }) => isActive ? "nav-current" : ""}>Edit Inventory</NavLink>
            <br />

            {/* <NavLink to="/admin/retire-inventory" className={({ isActive }) => isActive ? "nav-current" : ""}>Retire Inventory</NavLink>
            <br /> */}

            <NavLink to="/admin/manage-users" className={({ isActive }) => isActive ? "nav-current" : ""}>Manage Users</NavLink>
            <br />
        </div>
    )
}