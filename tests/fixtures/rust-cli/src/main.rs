use std::process::ExitCode;

fn main() -> ExitCode {
    match run() {
        Ok(_) => ExitCode::SUCCESS,
        Err(_) => ExitCode::FAILURE,
    }
}

fn run() -> Result<(), Error> {
    // TODO: parse two file paths, parse both as JSON, diff, print, exit code.
    Err(Error::NotImplemented)
}

#[derive(Debug)]
enum Error {
    NotImplemented,
    // TODO: Io(std::io::Error), Parse, ...
}
