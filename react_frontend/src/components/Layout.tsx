import NavBar from './NavBar'
import { Outlet } from 'react-router-dom'



export default function Layout() {
    
    return (
        <>
            <div id="top-half-page">
                <NavBar />
            </div>
            
            <div id="bottom-half-page">
                <Outlet />
            </div>
        </>
    )
}
