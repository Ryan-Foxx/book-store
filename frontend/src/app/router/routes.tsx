import { createBrowserRouter, RouterProvider } from "react-router-dom";
import { authRoutes } from "./auth.routes";
import { mainRoutes } from "./main.routes";

import MainLayout from "@/app/layouts/MainLayout";
import NotFoundPage from "@/pages/NotFoundPage";

const router = createBrowserRouter([
    {
        path: "/",
        Component: MainLayout,
        children: mainRoutes,
    },
    {
        path: "/auth",
        children: authRoutes,
    },
    {
        path: "*",
        Component: NotFoundPage,
    },
]);

function AppRouter() {
    return <RouterProvider router={router} />;
}

export default AppRouter;
