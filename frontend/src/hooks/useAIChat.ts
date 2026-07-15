import { useMutation } from "@tanstack/react-query";

import { chatWithAI } from "../services/aiService";

export const useAIChat = () => {
  return useMutation({
    mutationFn: chatWithAI,
  });
};