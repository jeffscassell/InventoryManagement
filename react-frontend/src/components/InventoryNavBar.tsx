import { NavLink } from "react-router-dom"



export default function InventoryNavBar() {

    return (
        <div className="inventory-nav-bar">
            <div className="nav-list">
                Category
                <br />
                <NavLink to="/inventory/book-table" className={({ isActive }) => isActive? "nav-current" : ""}>Book</NavLink>
                <br />
                <NavLink to="/inventory/device-table" className={({ isActive }) => isActive? "nav-current" : ""}>Device</NavLink>
                <br />
                <NavLink to="/inventory/io-cable-table" className={({ isActive }) => isActive? "nav-current" : ""}>IO Cable</NavLink>
                <br />
                <NavLink to="/inventory/equipment-table" className={({ isActive }) => isActive? "nav-current" : ""}>Equipment</NavLink>
                <br />
            </div>
        </div>
    )
}