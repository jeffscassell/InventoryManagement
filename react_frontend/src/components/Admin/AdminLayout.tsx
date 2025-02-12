import AdminNavBar from "./AdminNavBar"
import { Outlet } from "react-router-dom"



export default function AdminLayout() {
    return (
        <div id="admin-layout">
            <div id="admin-sidebar">
                <AdminNavBar />
            </div>

            <div id="admin-content">
                <Outlet />
            </div>
        </div>
    )
}