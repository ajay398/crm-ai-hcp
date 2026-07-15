import {
    BrowserRouter,
    Routes,
    Route,
} from "react-router-dom";

import DashboardLayout from "../layouts/DashboardLayout";
import InteractionPage from "../pages/interaction/InteractionPage";

const AppRouter = () => {
    return (
        <BrowserRouter>

            <Routes>

                <Route element={<DashboardLayout />}>

                    <Route
                        path="/"
                        element={<InteractionPage />}
                    />

                </Route>

            </Routes>

        </BrowserRouter>
    );
};

export default AppRouter;