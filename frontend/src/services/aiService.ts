import api from "../api/axios";

export interface AIChatRequest {
  message: string;
}

export interface AIChatResponse {
  tool?: string;

  success: boolean;

  message: string;

  data: any;
}

export const chatWithAI = async (
  request: AIChatRequest
): Promise<AIChatResponse> => {

  const response = await api.post(
    "/ai/chat",
    request
  );

  return response.data;
};