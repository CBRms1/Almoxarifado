const debug = msg => {
    return console.log("Debug -> ", msg)
}

const warn = msg => {
    return console.warn("Warn -> ", msg)
}

const error = msg => {
    return console.error("Error -> ", msg)
}

const logger = {
    debug: msg => debug(msg),
    warn: msg => warn(msg),
    error: msg => error(msg)
}

export default logger