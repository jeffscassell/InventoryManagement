import React from "react"



interface Record {
    name: string,
    inventorySerial: string,
    dateCheckedOut: Date,
    dateDue: Date,
    dateCheckedIn: Date | null
}

interface Props {
    data: Record[],
    rowsPerPage: number
}

export default function PaginatedRecords(props: Props) {
    // State for current page
    const [currentPage, setCurrentPage] = React.useState(1)

    // Calculate the total number of pages
    const totalPages = Math.ceil(props.data.length / props.rowsPerPage)

    // Calculate the starting and ending index of the current page data
    const startIndex = (currentPage - 1) * props.rowsPerPage
    const endIndex = startIndex + props.rowsPerPage
    const currentData = props.data.slice(startIndex, endIndex)



    // Function to handle page change
    const handlePageChange = (pageNumber: number) => {
        if (pageNumber >= 1 && pageNumber <= totalPages) {
            setCurrentPage(pageNumber)
        }
    }

    function getDaysRemaing(dueDate: Date): number {
        const sampleCurrentDate = new Date("2024-09-21 12:00")
        return Math.ceil((dueDate.getTime() - sampleCurrentDate.getTime()) / 1000 / 60 / 60 / 24)
    }

    function getDayName(dayNumber: number): string {
        let dayName = ""
        switch (dayNumber){
            case 0:
                dayName = "Sun"
                break
            case 1:
                dayName = "Mon"
                break
            case 2:
                dayName = "Tue"
                break
            case 3:
                dayName = "Wed"
                break
            case 4:
                dayName = "Thu"
                break
            case 5:
                dayName = "Fri"
                break
            case 6:
                dayName = "Sat"
                break
        }
        return dayName
    }

    function getTimeStamp(date: Date): string {
        return `${date.getFullYear()}-${date.getMonth() + 1}-${date.getDate()} (${getDayName(date.getDay())}) ${date.getHours()}:${date.getMinutes()}`
    }



    return (
        <div>
            {/* Table */}
            <table border={1}>
                <thead>
                    <tr>
                        <th>Name</th>
                        <th>Date Checked Out</th>
                        <th>Date Due</th>
                        <th>Date Checked In</th>
                        <th>Days Remaining</th>
                    </tr>
                </thead>
                <tbody>
                    {currentData.map((record, index) => (
                        <tr key={index} className={!record.dateCheckedIn && getDaysRemaing(record.dateDue) < 0 ? "overdue" : ""}>
                            <td>{record.name}</td>
                            <td>{getTimeStamp(record.dateCheckedOut)}</td>
                            <td>{getTimeStamp(record.dateDue)}</td>
                            <td>{record.dateCheckedIn ? getTimeStamp(record.dateCheckedIn) : ""}</td>
                            <td>{record.dateCheckedIn ? "" : getDaysRemaing(record.dateDue)}</td>
                        </tr>
                    ))}
                </tbody>
            </table>

            {/* Pagination Controls */}
            <div className="pagination">
                <button onClick={() => handlePageChange(currentPage - 1)} disabled={currentPage === 1}>
                    Previous
                </button>

                {/* Render page numbers */}
                {Array.from({ length: totalPages }, (_, index) => (
                    <button
                        key={index}
                        onClick={() => handlePageChange(index + 1)}
                        disabled={currentPage === index + 1}
                    >
                        {index + 1}
                    </button>
                ))}

                <button onClick={() => handlePageChange(currentPage + 1)} disabled={currentPage === totalPages}>
                    Next
                </button>
            </div>
        </div>
    )
}