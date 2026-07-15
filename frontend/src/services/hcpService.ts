import api from "../api/axios";

export interface HCP {
    id: number;
    first_name: string;
    last_name: string;
    specialty: string;
    hospital: string;
    city: string;
    state: string;
    phone?: string;
    email?: string;
    is_active: boolean;
}

export interface HCPResponse {
    success: boolean;
    message: string;
    data: {
        items: HCP[];
        page: number;
        size: number;
        total: number;
    };
}

export const searchHCPs = async (
    search: string
): Promise<HCPResponse> => {

    const response = await api.get("/hcps", {
        params: {
            page: 1,
            size: 10,
            search,
        },
    });

    return response.data;
};