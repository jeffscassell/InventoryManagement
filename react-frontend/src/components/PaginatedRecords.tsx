import { useNavigate, useSearchParams } from "react-router-dom"

import { Record } from "../types"



interface Props {
    data: Record[],
    rowsPerPage: number,
    hideCheckedIn?: boolean
}

export default function PaginatedRecords(props: Props) {

    // option to hide the Date Checked In column, for use by the Home component
    // default is to show the column if prop isn't provided
    const { hideCheckedIn } = {
        hideCheckedIn: false,
        ...props
    }

    const [searchParameters, setSearchParameters] = useSearchParams()

    const navigate = useNavigate()
    const currentPage = Number(searchParameters.get("page")) || 1

    // Calculate the total number of pages
    const totalPages = Math.ceil(props.data.length / props.rowsPerPage)

    // Calculate the starting and ending index of the current page data
    const startIndex = (currentPage - 1) * props.rowsPerPage
    const endIndex = startIndex + props.rowsPerPage
    const currentData = props.data.slice(startIndex, endIndex)



    // TODO add function to change rows displayed per page

    const handlePageChange = (pageNumber: number) => {
        if (pageNumber >= 1 && pageNumber <= totalPages) {
            setSearchParameters(oldParams => {
                return {
                    ...oldParams,
                    page: String(pageNumber)
                }
            })
        }
    }

    function handleRowClick(recordId: string) {
        navigate(`/record/${Number(recordId)}`)
    }

    function convertToLocalDatetime(timestamp: string): string {

        // const january = new Date(new Date().getFullYear(), 0, 1);  // Jan 1, typically standard time
        // const july = new Date(new Date().getFullYear(), 6, 1);     // Jul 1, typically DST if observed

        // const stdTimezoneOffset = january.getTimezoneOffset();      // Standard time offset
        // const dstTimezoneOffset = july.getTimezoneOffset();         // DST offset

        // const isDSTObserved = stdTimezoneOffset !== dstTimezoneOffset;
        // console.log("Is DST observed in this timezone?", isDSTObserved);

        // const currentOffset = new Date().getTimezoneOffset();
        // const isDSTActive = currentOffset !== stdTimezoneOffset;
        // console.log("Is DST active right now?", isDSTActive);

        //! bug
        // there appears to be a time discrepancywhen displaying old datetimes,
        // if the old datetime and the current datetime are in two DIFFERENT daylight savings times
        //* note: this is a theory as to the problem; needs confirming

        const utcDate = new Date(timestamp)
        return utcDate.toLocaleString()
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
                        {!hideCheckedIn && <th>Date Checked In</th>}
                        <th>Days Remaining</th>
                    </tr>
                </thead>
                <tbody>
                    {currentData.map((record, index) => (
                        <tr
                            key={index}
                            className={!record.dateCheckedIn && record.daysRemaining &&
                                record.daysRemaining < 0 ? "overdue" : ""}
                            style={{ cursor: "pointer" }}
                            onMouseUp={() => handleRowClick(record.id)}
                        >
                            <td>{record.name}</td>
                            <td>{convertToLocalDatetime(record.dateCheckedOut)}</td>
                            <td>{convertToLocalDatetime(record.dateDue)}</td>
                            {!hideCheckedIn && <td>{record.dateCheckedIn ? convertToLocalDatetime(record.dateCheckedIn) : ""}</td>}
                            <td>{record.dateCheckedIn ? "" : record.daysRemaining}</td>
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