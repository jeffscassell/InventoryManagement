import React from 'react'
// import Admin from './components/Admin'
import AddBook from './components/addInventory/AddBook'
import AddIO_Cable from './components/addInventory/AddIO_Cable'
import AddDevice from './components/addInventory/AddDevice'
import AddEquipment from './components/addInventory/AddEquipment'

function App() {

  return (
    <>
      <AddBook />
      <hr />
      <AddIO_Cable />
      <hr />
      <AddEquipment />
      <hr />
      <AddDevice />
    </>
  )
}

export default App
