import React from 'react'

import PaginatedRecords from '../components/PaginatedRecords'
import { sampleCurrentRecords } from '../sampleRecords'
import { Record } from '../types'



export default function Home() {

    const [records, setRecords] = React.useState<Record[]>([])



    React.useEffect(() => {
        // hit API for current records
        async function getRecords() {
            // try{
            //     const response = await axios.get()
            //     setRecords(...)
            // } catch (error) {
            //     console.error(error)
            // }


            // TODO replace after API development
            setRecords(sampleCurrentRecords)
        }

        getRecords()
    }, [])



    return (
        <PaginatedRecords data={records} rowsPerPage={2} hideCheckedIn={true} />
    )
}
