import { Navigate, type RouteObject } from "react-router-dom";

import SignUpPage from "@/pages/auth-pages/SignUpPage";
import SignInPage from "@/pages/auth-pages/SignInPage";
import ChangePasswordPage from "@/pages/auth-pages/ChangePasswordPage";
import ChangeUsernamePage from "@/pages/auth-pages/ChangeUsernamePage";

export const authRoutes: RouteObject[] = [
    {
        index: true,
        element: <Navigate to="/" replace />,
    },
    {
        path: "register",
        Component: SignUpPage,
    },
    {
        path: "login",
        Component: SignInPage,
    },
    {
        path: "change-password",
        Component: ChangePasswordPage,
    },
    {
        path: "change-username",
        Component: ChangeUsernamePage,
    },
];
