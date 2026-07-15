import { useMutation } from "@tanstack/react-query";

import { createInteraction } from "../services/interactionService";

export const useCreateInteraction = () => {
  return useMutation({
    mutationFn: createInteraction,
  });
};