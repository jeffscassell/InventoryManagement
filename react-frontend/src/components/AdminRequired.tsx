import React from 'react'
import { Navigate, Outlet } from 'react-router-dom'



export default function AdminRequired() {

  const isAdmin = true

  if (!isAdmin)
    return <Navigate to="/" />

  return <Outlet />
}
