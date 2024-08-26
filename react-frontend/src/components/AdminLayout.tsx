import AdminNavBar from "./AdminNavBar"
import { Outlet } from "react-router-dom"



export default function AdminLayout() {
    return (
        <>
            <AdminNavBar />
            <Outlet />
        </>
    )
}