import { Navigate, type RouteObject } from "react-router-dom";

import SignUpPage from "@/pages/auth-pages/SignUpPage";

export const authRoutes: RouteObject[] = [
    {
        index: true,
        element: <Navigate to="/" replace />,
    },
    {
        path: "register",
        Component: SignUpPage,
    },
];
