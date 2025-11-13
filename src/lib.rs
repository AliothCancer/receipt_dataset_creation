use pyo3::prelude::*;

/// A Python module implemented in Rust.
#[pymodule]
mod dataset_creation {
    use pyo3::prelude::*;
    use pyo3_polars::PyDataFrame;
    use polars::{frame::column::ScalarColumn, prelude::*};
    
    /// Formats the sum of two numbers as string.
    #[pyfunction]
    #[pyo3(text_signature = "(pydf: polars.DataFrame) ")]
    fn send_to_rust(pydf: PyDataFrame){
        let df: DataFrame = pydf.into();

        let arr = df.to_ndarray::<Float32Type>(IndexOrder::C).unwrap();

        
               
          
    }
}
