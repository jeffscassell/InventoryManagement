import React from 'react'

import ItemDetail from '../ItemDetail'



export default function CheckInInventory() {

    const [search, setSearch] = React.useState("")
    const [serial, setSerial] = React.useState("")

    // this is used so that ItemDetail will be unmounted and remounted between selections,
    // thus letting it update
    const [load, setLoad] = React.useState(false)


    function handleSubmit(event: React.FormEvent) {
        event.preventDefault()

        setSerial(`ICF-${search}`)
        setSearch("")
        setLoad(true)
    }

    React.useEffect(() => {
        if (load === true)
            setLoad(false)
    }, [load])


    return (
        <div id="checkin-layout">
            <div id="checkin-search">
                <form onSubmit={handleSubmit}>
                    Inventory Serial:
                    <br />
                    ICF-
                    <input
                        type="text"
                        id="search" value={search} autoComplete="off" required={true}
                        onChange={(e: React.ChangeEvent<HTMLInputElement>) => setSearch(e.target.value)}
                    />
                    <button style={{ marginLeft: "15px" }}>Submit</button>
                </form>
            </div>

            <hr />

            <div id="checkin-content">
                {serial && !load
                    ? <ItemDetail serial={serial} />
                    : `Item not found!`
                }
            </div>
        </div>
    )
}
