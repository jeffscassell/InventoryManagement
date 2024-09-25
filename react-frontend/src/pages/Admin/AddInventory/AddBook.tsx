import React from "react"
import AddInventoryFooter from "../../../components/Admin/AddInventoryFooter"



export default function AddBook() {

    const startingState = {
        title: "",
        author: "",
        edition: "",
        isbn: "",
        year: "",
        pages: ""
    }
    const [formData, setFormData] = React.useState(startingState)
    const requiredFields = [formData.title, formData.author, formData.isbn]

    let authors = ["Dan Abnett", "OccupyTheWeb", "Glen Cook", "Brandon Sanderson"]
    const id = React.useId()



    // React.useEffect(() => {
    //     // retrieve author list through API
    //     // retrieve storage locations through API
    // }, [])

    function handleOnChange(event: React.FormEvent<HTMLInputElement>) {
        const {name, value} = event.currentTarget

        setFormData(oldFormData => {
            return {
                ...oldFormData,
                [name]: value
            }
        })
    }
    


    return(
        <>
            <form className="form">
                <label htmlFor={id+"-title"}>Title</label>
                <br />
                <input
                    type="text"
                    className="form--input required"
                    name="title"
                    value={formData.title}
                    onChange={handleOnChange}
                    required
                    id={id+"-title"}
                />
                <br />
                <br />
                
                <label htmlFor={id+"-author"}>Author</label>
                <br />
                <input
                    type="search"
                    className="form--input required"
                    name="author"
                    value={formData.author}
                    onChange={handleOnChange}
                    required
                    id={id+"-author"}
                    list={id+"-authorDatalist"}
                />
                <datalist id={id+"-authorDatalist"}>
                    {authors.map((author, index) => <option value={author} key={index} />)}
                </datalist>
                <br />
                <br />
                
                <label htmlFor={id+"-bookEdition"}>Book Edition</label>
                <br />
                <input
                    type="text"
                    className="form--input"
                    name="edition"
                    value={formData.edition}
                    onChange={handleOnChange}
                    id={id+"-bookEdition"}
                />
                <br />
                <br />
                
                <label htmlFor={id+"-isbn"}>ISBN</label>
                <br />
                <input
                    type="text"
                    className="form--input required"
                    name="isbn"
                    value={formData.isbn}
                    onChange={handleOnChange}
                    required
                    id={id+"-isbn"}
                />
                <br />
                <br />

                <label htmlFor={id+"-publishingYear"}>Publishing Year</label>
                <br />
                <input
                    type="text"
                    className="form--input"
                    name="year"
                    value={formData.year}
                    onChange={handleOnChange}
                    id={id+"-publishingYear"}
                />
                <br />
                <br />

                <label htmlFor={id+"-pageCount"}>Page Count</label>
                <br />
                <input
                    type="text"
                    className="form--input"
                    name="pages"
                    value={formData.pages}
                    onChange={handleOnChange}
                    id={id+"-pageCount"}
                />
                <br />
                <br />

                {/* TODO add storage location selection */}
                {/* TODO add quantity selection, and modify returned serial field to include additional serials */}
                
                <AddInventoryFooter
                    formData={formData}
                    setFormData={setFormData}
                    startingState={startingState}
                    requiredFields={requiredFields}
                />
            </form>
        </>
    )
}