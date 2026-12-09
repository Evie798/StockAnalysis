import { createHash,randomBytes } from "crypto";

const hash = createHash('sha256');
const forbidden = "\"\'#;,.<>\{\}+*\\";

/**
 * checks entry for forbidden characters
 * @param {string} str 
 * @returns {bool} 
 */
function isClean(str){
    for (let i=0;i<forbidden.length;i++){
        if (str.includes(forbidden.charAt(i))){
            return false;
        }
    }
    return true;
}
/** checks the input of username and password for malicious code
 * @param {string} str: input of text
 * @returns the hashed string if clean otherwise an Error
 */
function hashInputFields(str){
    if (isClean(str)){
        const salt = randomBytes(32).toString('hex');
        return salt+":"+hash.update(str+salt);
    }
    else{
        throw new Error('Input not Clean');
    }
}
export {hashInputFields, isClean};

