import api from "../api/axios";

export const createInteraction = async (
  payload: unknown
) => {
  const response = await api.post(
    "/interactions",
    payload
  );

  return response.data;
};