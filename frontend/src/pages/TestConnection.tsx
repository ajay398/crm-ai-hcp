import { useEffect } from "react";

import { login } from "../services/authService";
import { getProducts } from "../services/productService";
import { saveToken } from "../utils/auth";

const TestConnection = () => {

  useEffect(() => {

    const test = async () => {

      try {

        const auth = await login({
          email: "ajay@gmail.com",
          password: "Admin@123",
        });

        saveToken(auth.data.access_token);

        console.log("Logged In");

        const products = await getProducts();

        console.log(products);

      } catch (error) {

        console.error(error);

      }

    };

    test();

  }, []);

  return <h2>Testing Backend Connection...</h2>;

};

export default TestConnection;
