import { useNavigate, useSearchParams } from "react-router-dom"

import { Record } from "../types"
import { TimeUtilities as utils } from "../utils"



interface Props {
    data: Record[],
    rowsPerPage: number,
    hideCheckedIn?: boolean
}

export default function PaginatedRecords(props: Props) {

    // todo add selection option to change how many records are shown per page
    //? create Record class to simplify interacting with records across other pages?

    // option to hide the Date Checked In column, for use by the Home component.
    // default is to show the column if prop isn't provided.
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



    return (
        <div className="paginated-records">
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
                            onMouseUp={() => handleRowClick(record.id)}
                        >
                            <td>{record.name}</td>
                            <td>{utils.convertToLocal(record.dateCheckedOut)}</td>
                            <td>{utils.convertToLocal(record.dateDue)}</td>
                            {!hideCheckedIn && <td>{record.dateCheckedIn
                                ? utils.convertToLocal(record.dateCheckedIn)
                                : ""}</td>}
                            <td>{record.dateCheckedIn ? "" : record.daysRemaining}</td>
                        </tr>
                    ))}
                </tbody>
            </table>

            {/* Pagination Controls */}
            <div className="pagination">
                <button
                    className="button" style={{ marginRight: "3px" }}
                    onClick={() => handlePageChange(currentPage - 1)}
                    disabled={currentPage === 1}
                >
                    Previous
                </button>

                {/* Render page numbers */}
                {Array.from({ length: totalPages }, (_, index) => (
                    <button
                        key={index} className="button"
                        onClick={() => handlePageChange(index + 1)}
                        disabled={currentPage === index + 1}
                    >
                        {index + 1}
                    </button>
                ))}

                <button
                    className="button" style={{ marginLeft: "3px" }}
                    onClick={() => handlePageChange(currentPage + 1)}
                    disabled={currentPage === totalPages}
                >
                    Next
                </button>
            </div>
        </div>
    )
}