use crawlora_boxofficemojo::{
    BoxofficemojoYearWorldwideParams, Client, ModelBoxofficemojoWorldwideYearResponseDoc,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .boxofficemojo
        .year_worldwide(BoxofficemojoYearWorldwideParams {
            year: Some(2024),
            ..Default::default()
        })
        .await?;
    let data: ModelBoxofficemojoWorldwideYearResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
