import { useQuery } from "@tanstack/react-query";
import { searchHCPs } from "../services/hcpService";

export const useHCPSearch = () => {
  return useQuery({
    queryKey: ["hcps"],
    queryFn: () => searchHCPs(""),
  });
};