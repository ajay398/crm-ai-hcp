import {
  createContext,
  useContext,
} from "react";

import type {
  ReactNode,
} from "react";

import {
  FormProvider,
  useForm,
} from "react-hook-form";

import type {
  UseFormReturn,
} from "react-hook-form";

import type {
  InteractionFormData,
} from "../types/interaction";

import {
  defaultInteractionValues,
} from "../utils/defaultInteractionValues";


interface InteractionContextType {
  methods: UseFormReturn<InteractionFormData>;
}

const InteractionContext =
  createContext<InteractionContextType | null>(
    null
  );

interface Props {
  children: ReactNode;
}

export const InteractionProvider = ({
  children,
}: Props) => {
  const methods =
    useForm<InteractionFormData>({
      defaultValues:
        defaultInteractionValues,
      mode: "onChange",
    });

  return (
    <InteractionContext.Provider
      value={{ methods }}
    >
      <FormProvider {...methods}>
        {children}
      </FormProvider>
    </InteractionContext.Provider>
  );
};

export const useInteractionContext = () => {
  const context = useContext(
    InteractionContext
  );

  if (!context) {
    throw new Error(
      "useInteractionContext must be used inside InteractionProvider"
    );
  }

  return context;
};