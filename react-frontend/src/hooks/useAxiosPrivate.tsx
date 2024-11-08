import React from "react"

import { axiosPrivate } from "../api/axios"
import useAuthorization from "./useAuthorization"
import useRefreshToken from "./useRefreshToken"



export default function useAxiosPrivate() {
    // handles attaching access token to each request via interceptors

    const refresh = useRefreshToken()
    const { authorization } = useAuthorization()


    React.useEffect(() => {
        const requestIntercept = axiosPrivate.interceptors.request.use(
            requestConfig => {
                // if request does not have an authorization header, this is an initial request
                // create the header and attach the user's access token
                if (!requestConfig?.headers["Authorization"]) {
                    requestConfig.headers["Authorization"] = `Bearer ${authorization.accessToken}`
                }

                return requestConfig
            },
            // if there's any errors with the request, pass it along as normal to be handled
            error => Promise.reject(error)
        )

        const responseIntercept = axiosPrivate.interceptors.response.use(
            response => response, // if response is OK, pass it along
            async (error) => {  // if response has an error
                const previousRequest = error?.config

                // handle errors that have a status code of 403 (forbidden)
                // this is assumed to be an expired access token
                // attempts to get a new access token via the refresh token stored in cookie
                if (error?.response?.status === 403 && !previousRequest?.sent) {
                    previousRequest.sent = true  // so that the response does not recurse infinitely

                    const newAccessToken = await refresh()
                    previousRequest.headers["Authorization"] = `Bearer ${newAccessToken}`
                    return axiosPrivate(previousRequest)  // re-send original request, now with new token
                }

                // if the error is anything else, pass it along to be handled as normal
                return Promise.reject(error)
            }
        )

        // disconnect interceptors when this function is (unloaded?) from a component
        return () => {
            axiosPrivate.interceptors.request.eject(requestIntercept)
            axiosPrivate.interceptors.response.eject(responseIntercept)
        }
    }, [authorization, refresh])


    return axiosPrivate
}