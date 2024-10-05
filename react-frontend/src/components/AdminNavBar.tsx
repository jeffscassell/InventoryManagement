import { Link } from "react-router-dom"



export default function AdminNavBar() {

    return (
        <div className="admin-nav-bar">
            <Link to="/admin">Check-In Inventory</Link>
            <br />

            <div className="nav-list">
                Add Inventory
                <br />
                <Link to="/admin/add-book">Add Book</Link>
                <br />
                <Link to="/admin/add-device">Add Device</Link>
                <br />
                <Link to="/admin/add-io-cable">Add IO Cable</Link>
                <br />
                <Link to="/admin/add-equipment">Add Equipment</Link>
                <br />
            </div>
            
            {/* <Link to="/admin/manage-inventory">Manage Inventory</Link>
            <br /> */}

            <Link to="/admin/edit-inventory">Edit Inventory</Link>
            <br />

            <Link to="/admin/retire-inventory">Retire Inventory</Link>
            <br />

            <Link to="/admin/manage-users">Manage Users</Link>
            <br />
        </div>
    )
}