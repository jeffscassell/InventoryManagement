import { useLocation, useParams } from 'react-router-dom'



export default function ItemDetail() {

    const parameters = useParams()
    const itemId = Number(parameters.id)

    const location = useLocation()
    const previousUrl = location.state?.from?.pathname || ""



    return (
        <div>
            ItemDetail
        </div>
    )
}
