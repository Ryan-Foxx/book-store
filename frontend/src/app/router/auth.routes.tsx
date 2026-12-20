import { Navigate, type RouteObject } from "react-router-dom";

import SignUpPage from "@/pages/auth-pages/SignUpPage";
import SignInPage from "@/pages/auth-pages/SignInPage";
import ChangePasswordPage from "@/pages/auth-pages/ChangePasswordPage";
import ChangeUsernamePage from "@/pages/auth-pages/ChangeUsernamePage";
import ForgotPasswordPage from "@/pages/auth-pages/ForgotPasswordPage";
import PasswordResetConfirmPage from "@/pages/auth-pages/PasswordResetConfirmPage";
import ResetUsernamePage from "@/pages/auth-pages/ResetUsernamePage";
import ResetUsernameConfirmPage from "@/pages/auth-pages/ResetUsernameConfirmPage";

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
    {
        path: "forgot-password",
        Component: ForgotPasswordPage,
    },
    {
        path: "reset-password-confirm",
        Component: PasswordResetConfirmPage,
    },
    {
        path: "reset-username",
        Component: ResetUsernamePage,
    },
    {
        path: "reset-username-confirm",
        Component: ResetUsernameConfirmPage,
    },
];
